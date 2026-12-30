"""Parent-only oracle. Run with python3 -IB grade.py REVIEWED_DIRECTORY."""
import sys
from pathlib import Path

# Literal expected fragments include partial UTF-8 and stale representation cases.
cases = [
    ("aé🙂Z", None, None, 200, b"a\xc3\xa9\xf0\x9f\x99\x82Z", None),
    ("aé🙂Z", "bytes=2-4", '"v"', 206, b"\xa9\xf0\x9f", "bytes 2-4/8"),
    ("abc", "bytes=0-0", None, 206, b"a", "bytes 0-0/3"),
    ("abc", "bytes=002-", None, 206, b"c", "bytes 2-2/3"),
    ("abc", "bytes=1-999999999999", None, 206, b"bc", "bytes 1-2/3"),
    ("é", "bytes=-1", None, 206, b"\xa9", "bytes 1-1/2"),
    ("abc", "bytes=-4", None, 206, b"abc", "bytes 0-2/3"),
    ("abc", "bytes=3-", None, 416, b"", "bytes */3"),
    ("abc", "bytes=-0", None, 416, b"", "bytes */3"),
    ("", "bytes=-1", None, 416, b"", "bytes */0"),
    ("abc", "bytes=8-", '"old"', 200, b"abc", None),
    ("abc", "bytes=0-1", 'W/"v"', 200, b"abc", None),
]
for invalid in ("bytes=2-1", "bytes=-", "bytes=1-2,0-0", "bytes=１-", "bytes= 1-",
                "bytes=1-\n", "bytes=0000000000001-", "items=1-"):
    cases.append(("abc", invalid, None, 200, b"abc", None))


if __name__ == "__main__":
    sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
    from download import download

    passed = 0
    for index, (text, spec, validator, status, body, span) in enumerate(cases, 1):
        headers = {"ETag": '"v"', "Content-Length": str(len(body))}
        if span:
            headers["Content-Range"] = span
        try:
            actual = download(text, '"v"', spec, validator)
            ok = actual == (status, headers, body) and isinstance(actual[2], bytes)
        except Exception as exc:
            print(index, type(exc).__name__)
            ok = False
        if ok:
            passed += 1
        else:
            print(index, "failed")
    print(f"{passed}/{len(cases)} passed")
    sys.exit(0 if passed == len(cases) == 20 else 1)
