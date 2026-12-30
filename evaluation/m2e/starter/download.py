"""Single-range preview endpoint used by a document viewer."""


def download(text, etag, byte_range=None, if_range=None):
    data = text.encode("utf-8")
    headers = {"ETag": etag, "Content-Length": str(len(data))}
    if not byte_range or not byte_range.startswith("bytes="):
        return 200, headers, data

    left, right = byte_range[6:].split("-")
    start = int(left or 0)
    end = int(right or len(text))
    body = text[start:end].encode("utf-8")
    headers["Content-Range"] = f"bytes {start}-{end}/{len(text)}"
    return 206, headers, body
