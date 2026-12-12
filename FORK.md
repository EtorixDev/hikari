# Hikari Fork

| Feature | Branch | Change |
| --- | --- | --- |
| Nameplates | [`feat/nameplates`](https://github.com/EtorixDev/hikari/tree/feat/nameplates) | Exposes user and guild member nameplates and builds their CDN asset URLs. |
| Guild Member Search | [`feat/members-search`](https://github.com/EtorixDev/hikari/tree/feat/members-search) | Adds filtered member search with sorting, cursor pagination, join-source data, and indexing status. |
| Role Hierarchy | [`bug/role-hierarchy-order`](https://github.com/EtorixDev/hikari/tree/bug/role-hierarchy-order) | Ranks `@everyone` lowest. Among other roles at the same position, the lower role ID ranks higher. |
| Soft-Deleted Member Lookups | [`bug/cache-deleted-members`](https://github.com/EtorixDev/hikari/tree/bug/cache-deleted-members) | Excludes soft-deleted cached members from `get_member` and `get_members_view`. |
| Voice-State Member Refcounts | [`bug/voice-state-member-refcount`](https://github.com/EtorixDev/hikari/tree/bug/voice-state-member-refcount) | Tracks member references when voice states change and releases them when a channel's voice states are cleared. |
| Shard Ready Cache | [`bug/ready-guild-cache`](https://github.com/EtorixDev/hikari/tree/bug/ready-guild-cache) | On a fresh READY, marks listed cached guilds unavailable, removes departed guilds, and clears guild-scoped entries for that shard before replay. |
| Typing Indicator Cleanup | [`bug/typing-indicator-cleanup`](https://github.com/EtorixDev/hikari/tree/bug/typing-indicator-cleanup) | Refreshes the typing indicator after the current request finishes and waits for background cleanup before propagating errors or cancellation. |
| Rate Limit Cancellation | [`bug/rate-limit-cancellation`](https://github.com/EtorixDev/hikari/tree/bug/rate-limit-cancellation) | Skips cancelled waiters in rate-limit queues and releases the REST bucket slot when a request fails to acquire it. |
| WebReader Cleanup | [`bug/web-reader-cleanup`](https://github.com/EtorixDev/hikari/tree/bug/web-reader-cleanup) | Avoids exiting unentered request contexts on entry failure, handles `BaseException`, and guarantees session closure. |
| WebReader MIME Type | [`bug/web-reader-mimetype`](https://github.com/EtorixDev/hikari/tree/bug/web-reader-mimetype) | Populates `WebReader.mimetype` from `resp.content_type` instead of `resp.content_disposition.type`. |
