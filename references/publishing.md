# Publishing operations

Read this reference for Buffer drafts, schedules, publishing, or social-account actions.

Read [platform fit](platforms.md) when adapting approved copy for a destination.

Buffer, reached through Composio, is the delivery adapter. Notion owns content history and approval. Buffer owns drafts, queues, schedules, and publication state.

## Buffer

Use the Composio CLI (`composio execute <slug>`). Discover the live tool schema before each write. Tool fields can change.

1. If Buffer is not connected, run `composio link buffer --no-browser --no-wait` and stop. Steven approves that login. Do not fall back to Typefully.
2. Run `BUFFER_GET_ACCOUNT_CONTEXT` and pick the channel by its stable id. X and LinkedIn are separate channels.
3. Inspect the queue with `BUFFER_LIST_POSTS` when timing matters. The free plan holds 10 scheduled posts per channel at a time. A draft does not use that slot.
4. Save a private draft with `BUFFER_CREATE_POST_DRAFT` unless Steven authorized another state. Set `ai_assisted` to true when an agent wrote the copy. One channel per draft.
5. Verify the returned post id and any review URL. Fetch the post when later state matters.
6. Write the verified Buffer post id, review URL when one exists, platform, status, and relevant timestamp back to the matching Notion record.

Queue, schedule, or publish with `BUFFER_PUBLISH_POSTS` only after explicit authorization:

- `add_to_queue` puts the post in that channel's queue.
- `custom_scheduled` needs `due_at`.
- `share_now` publishes immediately.

## Authorization

A request to draft permits drafting in chat. A request to save or queue a private draft permits that private write. Publishing, scheduling, replying, liking, reposting, deleting, following, and sending DMs require explicit authorization for the exact account, content, and action.

After a private write, report the platform, account, status, and review URL when Buffer returns one. After scheduling or publishing, verify the final state and return its URL.
