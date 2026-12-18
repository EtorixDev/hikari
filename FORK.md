# Hikari Fork

| Feature | Branch | Change |
| --- | --- | --- |
| Nameplates | [`feat/nameplates`](https://github.com/EtorixDev/hikari/tree/feat/nameplates) | Exposes global and guild collectibles, resolves display precedence, and builds nameplate asset URLs. |
| Modal Components | [`feat/modal-components`](https://github.com/EtorixDev/hikari/tree/feat/modal-components) | Builds and reads labeled inputs, selects, file uploads, radio groups, checkboxes, and text displays. Resolves selected entities and attachments. |
| Role Hierarchy | [`bug/role-hierarchy-order`](https://github.com/EtorixDev/hikari/tree/bug/role-hierarchy-order) | Ranks `@everyone` lowest. Among other roles at the same position, the lower role ID ranks higher. |
| Soft-Deleted Member Lookups | [`bug/cache-deleted-members`](https://github.com/EtorixDev/hikari/tree/bug/cache-deleted-members) | Excludes soft-deleted cached members from `get_member` and `get_members_view`. |
| Bot-Only Member Caching | [`bug/only-my-member-cache`](https://github.com/EtorixDev/hikari/tree/bug/only-my-member-cache) | Honors `only_my_member` and refreshes existing member references in messages and voice states. Requires `bug/cache-deleted-members` for visibility, `bug/ready-guild-cache` for shared message references, and `bug/shard-resume-user-id` for replay. |
| Member Chunk Presences | [`bug/member-chunk-presences`](https://github.com/EtorixDev/hikari/tree/bug/member-chunk-presences) | Caches presences from member chunks even when member caching is disabled. Requires `bug/presence-emoji-refcount` to release replaced activity emojis. |
| Presence Emoji Refcounts | [`bug/presence-emoji-refcount`](https://github.com/EtorixDev/hikari/tree/bug/presence-emoji-refcount) | Releases custom emoji references when a presence is replaced. |
| Voice-State Member Refcounts | [`bug/voice-state-member-refcount`](https://github.com/EtorixDev/hikari/tree/bug/voice-state-member-refcount) | Tracks member references when voice states change and releases them when a channel's voice states are cleared. |
| Shard Ready Cache | [`bug/ready-guild-cache`](https://github.com/EtorixDev/hikari/tree/bug/ready-guild-cache) | Reconciles guilds on a fresh READY, keeps invite codes unique per guild, clears messages by guild or channel, and releases shared references when replacing messages. |
| Shard Resume | [`bug/shard-resume-user-id`](https://github.com/EtorixDev/hikari/tree/bug/shard-resume-user-id) | Exposes the bot user ID during replay. Retains unsent automatic member requests and their announced nonces across resumes. Cancels obsolete requests. Requires `bug/shard-send-connection` and `bug/rate-limit-queue`. |
| Shard Disconnect Notification | [`bug/shard-disconnect-notification`](https://github.com/EtorixDev/hikari/tree/bug/shard-disconnect-notification) | Notifies listeners when the shard disconnects and finishes closing the socket before reconnecting. |
| Shard Handshake Cleanup | [`bug/shard-handshake-cleanup`](https://github.com/EtorixDev/hikari/tree/bug/shard-handshake-cleanup) | Stops heartbeat and event reader tasks after an interrupted handshake. Cancels pending shard startup on shutdown and pairs disconnect events with announced connections. |
| Gateway Sends | [`bug/shard-send-connection`](https://github.com/EtorixDev/hikari/tree/bug/shard-send-connection) | Keeps queued sends and rate limits on their original connection. If a shared presence update fails, pending sends on other shards are cancelled. Requires `bug/rate-limit-queue` so subsequent sends can proceed. |
| Guild Cache Recovery | [`bug/guild-create-cache`](https://github.com/EtorixDev/hikari/tree/bug/guild-create-cache) | Refreshes guild metadata and clears stale entries when a guild returns with empty collections. Preserves cached stickers when Discord omits the list. |
| Typing Indicator Cleanup | [`bug/typing-indicator-cleanup`](https://github.com/EtorixDev/hikari/tree/bug/typing-indicator-cleanup) | Refreshes the typing indicator after the current request finishes and waits for background cleanup before propagating errors or cancellation. |
| Rate Limit Queue | [`bug/rate-limit-queue`](https://github.com/EtorixDev/hikari/tree/bug/rate-limit-queue) | Skips completed and cancelled requests in global and windowed rate limit queues without consuming capacity. |
| REST Bucket Acquisition | [`bug/rest-bucket-acquire`](https://github.com/EtorixDev/hikari/tree/bug/rest-bucket-acquire) | Releases reserved slots when acquisition fails or is cancelled. Rechecks capacity when a waiter wakes. Requires `bug/rate-limit-queue` for subsequent requests to proceed. |
| WebReader | [`bug/web-reader`](https://github.com/EtorixDev/hikari/tree/bug/web-reader) | Uses the HTTP content type for `WebReader.mimetype`. Exits only successfully entered request contexts and closes the session even if entry or cleanup fails. |

## Maintenance

- Keep `master` aligned with [upstream](https://github.com/hikari-py/hikari). Start each independent change from `master` on a `feat/` or `bug/` branch.
- Review related upstream proposals and implement the behavior Washiza needs on its own schedule. Follow Hikari's public API, documentation, and testing conventions.
- Test each branch against `master` before merging it into `washiza/main`. Verify the combined changes and keep the table in sync with the active branches.
- During each upstream sync, compare overlapping implementations. Adopt upstream behavior where it meets Washiza's needs, update callers, and retain only the remaining differences. Retire superseded branches and remove their entries.
