# Hikari Fork

| Feature | Branch | Change |
| --- | --- | --- |
| Nameplates | `feat/nameplates` | Exposes user and guild member nameplates and builds their CDN asset URLs. |
| Guild Member Search | `feat/members-search` | Adds filtered member search with sorting, cursor pagination, join-source data, and indexing status. |
| Role Hierarchy | `bug/role-hierarchy-order` | Ranks `@everyone` lowest. Among other roles at the same position, the lower role ID ranks higher. |
| Soft-Deleted Member Lookups | `bug/cache-deleted-members` | Excludes soft-deleted cached members from `get_member` and `get_members_view`. |
| Voice-State Member Refcounts | `bug/voice-state-member-refcount` | Tracks member references when voice states change and releases them when a channel's voice states are cleared. |
| Typing Indicator Cleanup | `bug/typing-indicator-cleanup` | Respects REST rate limits while refreshing the typing indicator and finishes background cleanup before propagating errors or cancellation. |
| WebReader Cleanup | `bug/web-reader-cleanup` | Avoids exiting unentered request contexts on entry failure, handles `BaseException`, and guarantees session closure. |
| WebReader MIME Type | `bug/web-reader-mimetype` | Populates `WebReader.mimetype` from `resp.content_type` instead of `resp.content_disposition.type`. |
