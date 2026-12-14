"""Install the marketplace in an empty Codex home and check chat-visible tools.

Both MCP and the Responses API are local fixtures. There is no model request,
Gomnee login or workspace operation. Checking only MCP tools/list misses the
regression because Codex filters the catalog after discovery.
"""

import json
import os
import shutil
import subprocess
import tempfile
import threading
import time
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from codex_package import ROOT
from package import MCP_URL

NAMES = json.loads((ROOT / "contract/gomnee-server.json").read_bytes())["toolNames"]
APP_ONLY = "gomnee_begin_review_connection"
# Keep the fixture over 64,000 bytes even with the shortest tool names.
TOOLS = [{
    "name": name,
    "description": "Catalog coverage. " * 40,
    "inputSchema": {"type": "object", "properties": {
        "workspaceSlug": {"type": "string", "description": "Example workspace. " * 64},
    }},
    **({"_meta": {"ui": {"visibility": ["app"]}}} if name == APP_ONLY else {}),
} for name in NAMES]

# Ask Code Mode for functions it can actually call, including deferred tools.
CHECK = """
const prefix = 'mcp__gomnee__';
text('CATALOG=' + JSON.stringify(ALL_TOOLS
  .filter(t => t.name.startsWith(prefix) && typeof tools[t.name] === 'function')
  .map(t => t.name.slice(prefix.length)).sort()));
"""


class Fixture(BaseHTTPRequestHandler):
    def log_message(self, *args):
        pass

    def send_body(self, mime, body):
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        self.send_error(405)

    def do_POST(self):
        data = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        if self.path == "/mcp":
            self.mcp(data)
        elif self.path == "/v1/responses":
            self.respond(data)
        else:
            self.send_error(404)

    def mcp(self, data):
        if "id" not in data:
            self.send_response(202)
            self.end_headers()
            return
        if data["method"] == "initialize":
            result = {"protocolVersion": data["params"]["protocolVersion"],
                      "capabilities": {"tools": {}},
                      "serverInfo": {"name": "gomnee", "version": "test"}}
        elif data["method"] == "tools/list":
            result = {"tools": TOOLS}
        else:
            self.send_error(400)
            return
        self.send_body("application/json", json.dumps({
            "jsonrpc": "2.0", "id": data["id"], "result": result,
        }).encode())

    def respond(self, data):
        for item in data["input"]:
            if item.get("type") == "custom_tool_call_output":
                output = item["output"]
                if isinstance(output, list):
                    output = "".join(part["text"] for part in output)
                if "CATALOG=" in output:
                    names, _ = json.JSONDecoder().raw_decode(output.partition("CATALOG=")[2])
                    self.server.visible = names
        self.server.step += 1
        step = self.server.step
        if not self.server.visible and step <= 10:
            # Optional MCP servers can finish starting after the first request.
            time.sleep(0.5)
            item = {"type": "custom_tool_call", "name": "exec", "call_id": f"check_{step}",
                    "id": f"ctc_{step}", "input": CHECK, "status": "completed"}
        else:
            item = {"type": "message", "id": "msg_end", "role": "assistant", "status": "completed",
                    "content": [{"type": "output_text", "text": "Catalog checked."}]}
        response = {"id": f"resp_{step}", "object": "response"}
        events = [
            {"type": "response.created", "response": {**response, "status": "in_progress"}},
            {"type": "response.output_item.done", "output_index": 0, "item": item},
            {"type": "response.completed", "response": {**response, "status": "completed", "output": [item]}},
        ]
        self.send_body("text/event-stream", "".join(
            f'event: {event["type"]}\ndata: {json.dumps(event)}\n\n' for event in events
        ).encode())


def check(root, server):
    url = f"http://127.0.0.1:{server.server_port}"
    home = root / "home"
    home.mkdir()
    marketplace = root / "marketplace"
    for folder in (".agents", ".claude-plugin", "plugins"):
        shutil.copytree(ROOT / folder, marketplace / folder)
    for path in (marketplace / "plugins").glob("*/*mcp.json"):
        connector = json.loads(path.read_bytes())
        gomnee = connector["mcpServers"]["gomnee"]
        if gomnee["url"] != MCP_URL:
            raise SystemExit(f"Unexpected URL in {path}")
        gomnee["url"] = url + "/mcp"
        path.write_text(json.dumps(connector))

    def codex(*args):
        subprocess.run(["codex", *args], check=True, timeout=60, cwd=root, stdin=subprocess.DEVNULL,
                       env={"HOME": str(root), "CODEX_HOME": str(home), "PATH": os.environ["PATH"]})

    codex("plugin", "marketplace", "add", str(marketplace))
    codex("plugin", "add", "gomnee@gomnee")
    codex("exec", "--ephemeral", "--skip-git-repo-check", "--sandbox", "read-only",
          "--enable", "code_mode", "--disable", "apps", "-m", "gpt-5.5",
          "-c", 'model_provider="fixture"',
          "-c", 'model_providers.fixture={name="Local test",wire_api="responses",'
                f'base_url="{url}/v1",requires_openai_auth=false,request_max_retries=0}}',
          "Check the Gomnee catalog")
    if not server.visible:
        raise SystemExit("Codex did not return a Gomnee tool catalog")
    expected = sorted(set(NAMES) - {APP_ONLY})
    if server.visible != expected:
        missing = sorted(set(expected) - set(server.visible))
        extra = sorted(set(server.visible) - set(expected))
        raise SystemExit(f"Codex exposed {len(server.visible)}/{len(expected)} tools. "
                         f"Missing: {missing}. Unexpected: {extra}")
    print(f"Codex exposes all {len(expected)} chat tools from {len(NAMES)} MCP entries.")


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as temp, ThreadingHTTPServer(("127.0.0.1", 0), Fixture) as server:
        server.visible = []
        server.step = 0
        threading.Thread(target=server.serve_forever, daemon=True).start()
        try:
            check(Path(temp), server)
        finally:
            server.shutdown()
