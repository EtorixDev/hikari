# Hikari Fork

| Feature | Branch | Change |
| --- | --- | --- |
| Nameplates | [`feature/nameplates`](https://github.com/EtorixDev/hikari/tree/feature/nameplates) | Exposes global and guild collectibles, resolves display precedence, and builds nameplate asset URLs. |
| Message Components | [`feature/message-components`](https://github.com/EtorixDev/hikari/tree/feature/message-components) | Builds and reads overflow menus, menu actions, collapsibles, and thumbnail sizes. Sets the Components V2 flag for rows with overflow menus. |
| Modal Components | [`feature/modal-components`](https://github.com/EtorixDev/hikari/tree/feature/modal-components) | Builds and reads labeled inputs, selects, file uploads, radio groups, checkboxes, color pickers, and text displays. Resolves selected entities and attachments. |
| Role Hierarchy | [`bugfix/role-hierarchy-order`](https://github.com/EtorixDev/hikari/tree/bugfix/role-hierarchy-order) | Ranks `@everyone` lowest. Among other roles at the same position, the lower role ID ranks higher. |
| Soft-Deleted Member Lookups | [`bugfix/cache-deleted-members`](https://github.com/EtorixDev/hikari/tree/bugfix/cache-deleted-members) | Excludes soft-deleted cached members from `get_member` and `get_members_view`. |
| Bot-Only Member Caching | [`bugfix/only-my-member-cache`](https://github.com/EtorixDev/hikari/tree/bugfix/only-my-member-cache) | Honors `only_my_member` and refreshes existing member references in messages and voice states. Requires `bugfix/cache-deleted-members` for visibility, `bugfix/ready-guild-cache` for shared message references, and `bugfix/shard-resume-user-id` for replay. |
| Member Chunk Presences | [`bugfix/member-chunk-presences`](https://github.com/EtorixDev/hikari/tree/bugfix/member-chunk-presences) | Caches presences from member chunks even when member caching is disabled. Requires `bugfix/presence-emoji-refcount` to release replaced activity emojis. |
| Presence Emoji Refcounts | [`bugfix/presence-emoji-refcount`](https://github.com/EtorixDev/hikari/tree/bugfix/presence-emoji-refcount) | Releases custom emoji references when a presence is replaced. |
| Voice-State Member Refcounts | [`bugfix/voice-state-member-refcount`](https://github.com/EtorixDev/hikari/tree/bugfix/voice-state-member-refcount) | Tracks member references when voice states change and releases them when a channel's voice states are cleared. |
| Shard Ready Cache | [`bugfix/ready-guild-cache`](https://github.com/EtorixDev/hikari/tree/bugfix/ready-guild-cache) | Reconciles guilds on a fresh READY, keeps invite codes unique per guild, clears messages by guild or channel, and releases shared references when replacing messages. |
| Shard Resume | [`bugfix/shard-resume-user-id`](https://github.com/EtorixDev/hikari/tree/bugfix/shard-resume-user-id) | Exposes the bot user ID during replay. Retains unsent automatic member requests and their announced nonces across resumes. Cancels obsolete requests. Requires `bugfix/shard-send-connection` and `bugfix/rate-limit-cancellation`. |
| Shard Disconnect Notification | [`bugfix/shard-disconnect-notification`](https://github.com/EtorixDev/hikari/tree/bugfix/shard-disconnect-notification) | Notifies listeners when the shard disconnects and finishes closing the socket before reconnecting. |
| Shard Handshake Cleanup | [`bugfix/shard-handshake-cleanup`](https://github.com/EtorixDev/hikari/tree/bugfix/shard-handshake-cleanup) | Stops heartbeat and event reader tasks after an interrupted handshake. Cancels pending shard startup on shutdown and pairs disconnect events with announced connections. |
| Gateway Sends | [`bugfix/shard-send-connection`](https://github.com/EtorixDev/hikari/tree/bugfix/shard-send-connection) | Keeps queued sends and rate limits on their original connection. If a shared presence update fails, pending sends on other shards are cancelled. Requires `bugfix/rate-limit-cancellation` so subsequent sends can proceed. |
| Guild Cache Recovery | [`bugfix/guild-create-cache`](https://github.com/EtorixDev/hikari/tree/bugfix/guild-create-cache) | Refreshes guild metadata and clears stale entries when a guild returns with empty collections. Preserves cached stickers when Discord omits the list. |
| Typing Indicator Cleanup | [`bugfix/typing-indicator-cleanup`](https://github.com/EtorixDev/hikari/tree/bugfix/typing-indicator-cleanup) | Refreshes the typing indicator after the current request finishes and waits for background cleanup before propagating errors or cancellation. |
| Rate Limit Cancellation | [`bugfix/rate-limit-cancellation`](https://github.com/EtorixDev/hikari/tree/bugfix/rate-limit-cancellation) | Skips cancelled waiters in rate-limit queues and releases the REST bucket slot when a request fails to acquire it. |
| WebReader | [`bugfix/web-reader`](https://github.com/EtorixDev/hikari/tree/bugfix/web-reader) | Uses the HTTP content type for `WebReader.mimetype`. Exits only successfully entered request contexts and closes the session even if entry or cleanup fails. |

## Maintenance

- Keep `master` aligned with [upstream](https://github.com/hikari-py/hikari). Start each independent change from `master` on a `feature/` or `bugfix/` branch.
- Review related upstream proposals and implement the behavior Washiza needs on its own schedule. Follow Hikari's public API, documentation, and testing conventions.
- Test each branch against `master` before merging it into `washiza/main`. Verify the combined changes and keep the table in sync with the active branches.
- During each upstream sync, compare overlapping implementations. Adopt upstream behavior where it meets Washiza's needs, update callers, and retain only the remaining differences. Retire superseded branches and remove their entries.
