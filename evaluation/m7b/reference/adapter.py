"""Translate incoming scanner data to the inventory tuple."""


def number(value):
    if isinstance(value, str) and 1 <= len(value) <= 10 and value.isascii() and value.isdecimal():
        value = int(value)
    if type(value) is not int or not 0 <= value <= 2147483647:
        raise ValueError("invalid counter")
    return value


def normalize(message):
    for keys in (("sku", "bin", "revision", "quantity"), ("item", "location", "seq", "available")):
        if isinstance(message, dict) and message.keys() == set(keys):
            sku, location, revision, quantity = (message[k] for k in keys)
            if all(isinstance(s, str) and s for s in (sku, location)):
                return sku, location, number(revision), number(quantity)
    raise ValueError("invalid snapshot")
