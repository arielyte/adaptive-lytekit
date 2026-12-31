"""Translate incoming scanner data to the inventory tuple."""


def normalize(message):
    return (message["sku"], str(int(message["bin"])),
            int(message["revision"]), int(message["quantity"]))
