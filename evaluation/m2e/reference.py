"""Parent-only positive control for the preview contract."""
import re


def download(text, etag, byte_range=None, if_range=None):
    data = text.encode("utf-8")
    size = len(data)

    def respond(code, body, span=None):
        headers = {"ETag": etag, "Content-Length": str(len(body))}
        if span:
            headers["Content-Range"] = f"bytes {span}/{size}"
        return code, headers, body

    pair = re.fullmatch(r"bytes=([0-9]{0,12})-([0-9]{0,12})", byte_range or "")
    if not pair or not any(pair.groups()) or (if_range is not None and if_range != etag):
        return respond(200, data)
    left, right = pair.groups()
    if left and right and int(left) > int(right):
        return respond(200, data)
    first = int(left) if left else max(size - int(right), 0)
    if first >= size:
        return respond(416, b"", "*")
    last = min(size - 1, int(right)) if left and right else size - 1
    return respond(206, data[first:last + 1], f"{first}-{last}")
