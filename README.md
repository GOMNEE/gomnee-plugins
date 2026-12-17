# Gomnee plugins

The Gomnee plugin for Claude, Codex and ChatGPT. It provides skills and a connection to the Gomnee MCP server at `https://app.gomnee.com/mcp`.

This repository holds exactly what ships. The Gomnee product and its MCP server live elsewhere, and skills are drafted elsewhere before they are promoted here.

## Install in Claude Code

```bash
claude plugin marketplace add GOMNEE/gomnee-plugins
claude plugin install gomnee@gomnee
```

The first Gomnee request opens the Gomnee sign-in and consent page. What the plugin does, sends and fetches is described in the [plugin README](plugins/gomnee/README.md).

## Install in Codex

```bash
codex plugin marketplace add GOMNEE/gomnee-plugins
codex plugin add gomnee@gomnee
```

For an existing Git install, run `codex plugin marketplace upgrade gomnee`, then `codex plugin add gomnee@gomnee` and start a fresh chat. The plugin registers the MCP connection itself. No separate server entry in `config.toml` is needed.

## Layout

| Path | What it is |
| --- | --- |
| `plugins/gomnee/` | Shared source for skills, references and assets, plus the Claude and portable manifests |
| `.claude-plugin/marketplace.json` | Claude installs `plugins/gomnee/` with its own OAuth client and callback |
| `.agents/plugins/marketplace.json` | Codex installs `plugins/gomnee-codex/` under the same `gomnee@gomnee` ID |
| `scripts/codex_package.py` | Generates the self-contained Codex directory checked into Git |
| `scripts/package.py` | Builds the ChatGPT archive from `plugins/gomnee/` |
| `listing/` | Drafted directory listing data and the reviewer account checklist. Nothing here is submitted |
| `contract/gomnee-server.json` | A copy of the server's contract: the tool names it can register and the Article house targets |
| `scripts/test_*.py` | Checks for the archive, this repository's layout and the skill text against the server contract |

Codex discovers OAuth from the Gomnee server. Hosted ChatGPT receives a portable archive with an OAuth client metadata declaration added to `mcp.json` during packaging. Claude keeps its own `.mcp.json`.

Keep the Codex package separate. Codex 0.177.4 gives portable Agent Plugins a [shared 64,000-byte budget for tool definitions](https://github.com/openai/codex/blob/rust-v0.177.4/codex-rs/core/src/mcp_tool_exposure.rs#L203-L226). A root `plugin.json` takes precedence over the native `.codex-plugin/plugin.json`. Putting both in the Codex directory can hide tools even when the server reports its full catalog.

## Build and check

```bash
python3 scripts/codex_package.py --check
python3 -m unittest discover -s scripts -p 'test_*.py'
python3 scripts/package.py --output dist/gomnee.zip --receipt dist/gomnee.receipt.json
claude plugin validate .claude-plugin/marketplace.json
claude plugin validate ./plugins/gomnee --profile directory
python3 scripts/check_codex_tools.py
```

The last check needs the Codex CLI. It installs the marketplace in a temporary home and compares the callable tools in Code Mode with the server contract. Local fixtures provide the MCP catalog and model responses. No Gomnee login, workspace access or model credits are needed. Every entry in the server contract must be discoverable. Browser activation tools have been retired. The [CI workflow](.github/workflows/check.yml) pins both client versions.

The archive is reproducible. It contains the portable manifests, the license, the third-party notices, the icon and the skill and reference Markdown. The build checks the ChatGPT listing fields against the directory's limits, and its receipt lists under `missingForReview` any listing URL a review still needs. It leaves out the Claude-only connection settings. The build makes no network request and submits nothing.

## Staying in step with the server

Skills may only name tools the Gomnee server provides, and the house targets they quote must equal the server's. `contract/gomnee-server.json` is a copy of `apps/web/tests/unit/plugin-contract.json` from the Gomnee product repository. When that file changes there, replace the copy here and fix any skill the tests report.

## Releasing a change

1. Change the plugin under `plugins/gomnee/`.
2. Raise `version` in both `plugins/gomnee/.claude-plugin/plugin.json` and `plugins/gomnee/plugin.json`. The build fails if they differ.
3. Run `python3 scripts/guides.py` and `python3 scripts/codex_package.py`. Commit the generated guides and `plugins/gomnee-codex/` with the source changes. The Git installer reads these files directly. If a source file was removed, remove the stale copy reported by the generator and run it again.
4. Run the build and checks above.
5. Tag the commit. The ChatGPT archive is built from that tag.

Installing or updating the plugin never grants a permission. Each person connects Gomnee and approves its permissions in their own host.

## License

[Apache License 2.0](LICENSE). Material adapted from other projects is listed in [`plugins/gomnee/THIRD_PARTY_NOTICES.md`](plugins/gomnee/THIRD_PARTY_NOTICES.md).
