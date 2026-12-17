---
name: social
description: Find uploaded photos, videos, PDFs and saved drafts in Gomnee, prepare Instagram, YouTube or LinkedIn posts, review a schedule, move or cancel a delivery, and check its outcome without sending twice.
---

# Social

Read [Working with Gomnee](../../references/working-with-gomnee.md) first. Use the tools and fields the connected server advertises. Read the relevant tool notes with `gomnee_guide` before the first write or publication command. A standalone post needs no Article.

## Start with the workspace and account

1. Match the person's workspace in `gomnee_list_workspaces`. Ask when the choice is unclear. Read `gomnee_list_social_accounts` and check its pages, channel, account label, standalone support and publishing access. Confirm the exact account when several fit.
2. Reading posts, reading uploaded media, saving drafts and publishing require separate permissions. A permission failure leaves the account's status unknown. If the client only says “Insufficient scope”, open the Gomnee connection settings, reconnect and review the permission for the operation that failed. Start a fresh session and repeat the read. An empty successful page is different from denied access. Never reconnect a destination or broaden access on the person's behalf.
3. For an existing draft use `gomnee_list_social_drafts` with the account, channel or update window and follow nextOffset. Use `gomnee_review_social_draft` with its postId and expectedRevisionId. Older servers without draft discovery require the saved post link or ID. For an existing schedule go directly to the receipt steps below.

## Prepare a draft

For Google Drive, return the signed-in drivePickerUrl from `gomnee_list_social_media` when available. The owner selects files, confirms rights and saves copies to Assets. Recover an interrupted import with driveImports set to recent, even if Picker is unavailable. Match the names and createdAt, then read the exact importId. Keep position order and include the required credits. Use only saved items with a reference. A missing or pending copy is no reason to repeat the whole batch. Ask which file belongs in each role when ambiguous. Never request a sharing link or credential.

- Use `gomnee_list_social_media` with the channel. Follow nextCursor and resolve ambiguous names using the upload date, dimensions and duration. File details alone do not describe the picture. Keep private media in Gomnee. Ask for clarification when selection depends on what the picture shows. Copy the exact uploaded items in order, preserving their digests.
- Check photoChecks for the intended use and videoChecks for video placement or cover. A cover may fit when a feed photo would fail. Check the complete draft and include all required credits. Avoid unsupported placements.
- On Instagram use feed for one photo or an ordered carousel of photos and videos, reel for a single Reel, and story for one photo or video with empty text. A Reel can use a cover photo or a frame strictly before the end. Leave a Story or carousel video without a cover.
- On LinkedIn use feed and verify the intended person or company Page. For text and an optional public HTTPS link, send an empty media list and put the link in linkUrl once. For a PDF use one checked document item and a title. Keep its exact digest. Omit linkUrl. Review the saved file in Gomnee. A PDF prepared from an Article keeps its original Article workflow.
- On YouTube use the placement indicated by the video check. Ask for the title, visibility and made-for-kids decision if missing. Confirm an unlisted link's audience. A custom thumbnail and publication have separate outcomes.
- Once the person requests a saved draft, use `gomnee_save_social_media_draft` with a new commandId. For edits include postId and the current expectedVersion. Reuse an ID only for the identical request after an unclear result. For a conflict or matchesRequest false, keep the proposed changes, read the current revision and resolve the difference. Never overwrite another editor's changes silently.

## Review and schedule

For several accounts, save one draft per account with a shared compositionId and separate command IDs. If any save fails, recover that draft before review. Include compositionId and one member’s postId in the review. Compare the returned group with every intended account. If an account is missing, blocked or changed, stop and resolve it. Show the complete list and proposed time, then open reviewUrl for one signed-in decision. Never loop through single approvals. After approval, repeat the group review without a proposed time. Check each returned delivery separately using its postId and deliveryId. Never resend a sibling while recovering another account.

Use the smallest necessary access. Omit reviewAccess for an ordinary read. When offered, preview adds media read and approval adds publish for a specific time. Saving needs work. An account with publishing disabled needs an owner in Warehouse → Sources. Missing client consent is a separate issue. Check the review route before asking for a viewer connection. For an unsupported original, open the exact signed-in review in Gomnee.

Read the exact saved revision with `gomnee_review_social_draft`. For scheduling include a future instant with an explicit offset and a named time zone. Without a card, show the owner the account, format, media order, text, settings, cover and returned local date and time. Check that the time is still in the future. If the review changed or expired, review again.

When an interactive review appears, let the owner decide on the card. The card already shows the account, text, media, cover and time, so do not repeat them. Reply in one or two short sentences that say only what the owner does next, such as give a day and time or decide in the card. They can connect a Social viewer, inspect the saved media and choose **Approve & schedule**. Check the full caption and credits on a photo, every slide in order on a carousel, and the selected cover or frame on a Reel. Stories carry no caption. For a private YouTube video or a private or unlisted Short, check the exact title, audience, visibility and any thumbnail. For an unlisted Short, make clear that anyone with the link can watch and reshare it. The card labels that action **Approve & schedule unlisted**. An open card, a connected viewer and media playback never imply consent. If they request changes, save the agreed edits and show a new review. Never ask them to paste a connection code or private playback link into chat.

After a card decision, read the saved status. Never schedule again from chat. Check the draft without a proposed time. Follow delivery for the current result. If it is empty, check lastAttempt for a failed or cancelled attempt on this revision and read that receipt before proposing a new decision. If the result is unclear, stop and check the Queue. A host refusal ends that attempt. A scheduled receipt means the post is waiting.

When reviewRoute is gomnee, open reviewUrl and let the owner decide there. Check the resulting receipt before taking any other action. For a single post with chat review available but no card in this host, show the exact proposal. Only after explicit confirmation in chat pass the unchanged scheduleRequest and postId to `gomnee_schedule_social_post` with confirm true. Keep the deliveryId and postId. After a lost response check for an existing delivery first. Only the identical approved request can be retried if the first one was never accepted.

## Recover a delivery in a fresh conversation

1. Use `gomnee_list_social_schedule` for the channel and a time window with an inclusive start and exclusive end. Use the local offset at each endpoint. Follow nextOffset. A scheduled Reel can be found with the day and account alone.
2. Call `gomnee_get_social_delivery` with both IDs for each candidate. Match the account, content and local time. If more than one matches, ask which one. Report the exact state. Only published confirms delivery.
3. For a move or cancellation check allowedActions and the latest scheduleVersion, including zero. Show the precise change. After fresh owner confirmation use `gomnee_change_social_schedule` once with a fresh commandId. Read the same receipt again. A cancelled slot remains in history. A replacement needs a new review and confirmation.
4. For outcome_unknown the post may already be live. Check the same receipt after nextCheckAt when provided, and check the account if needed. Never resend. A saved read does not trigger a provider lookup. Keep requested visibility distinct from a later provider observation. Report a thumbnail refusal separately. Keep missing or pending measurements distinct from measured zero and withhold restricted links.
