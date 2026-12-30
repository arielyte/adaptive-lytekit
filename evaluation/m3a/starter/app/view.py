"""Public notice entry point."""


def notice(catalog, cache, name, locale):
    return cache.get(name, locale, catalog.lookup)
