# Notice contract

`app.view.notice(catalog, cache, name, locale)` returns the requested translation, falling back to English if absent. A cached result belongs to the requested pair of notice name and locale. Keep that pair isolated across calls, even when one locale falls back. Repeating the same pair must reuse the cached value without another catalog call. Unknown names raise KeyError and leave the cache unchanged. Preserve the callable signatures.
