"""Translation lookup and English fallback."""


class Catalog:
    def __init__(self, messages):
        self.messages = messages

    def lookup(self, name, locale):
        versions = self.messages[name]
        return versions[locale] if locale in versions else versions["en"]
