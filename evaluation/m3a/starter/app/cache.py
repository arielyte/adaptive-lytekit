"""In-process notice cache."""


class NoticeCache:
    def __init__(self):
        self.entries = {}

    def get(self, name, locale, load):
        if name not in self.entries:
            self.entries[name] = load(name, locale)
        return self.entries[name]
