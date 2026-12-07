"""Recover the save time hidden in /ID[1] of a PDF written by qpdf / pikepdf.

qpdf (QPDFWriter::generateID, non-deterministic mode) computes
    MD5( str(unix_time) + filename + " " + " QPDF " + " " + value for every string in /Info, keys sorted )
pikepdf writes through a custom pipeline, so filename == "custom pipeline".
"""
import sys, hashlib, datetime, pikepdf
path, start, end = sys.argv[1], sys.argv[2], sys.argv[3]
names = sys.argv[4:] or ["custom pipeline"]
pdf = pikepdf.open(path)
target = bytes(pdf.trailer.ID[1])
info = pdf.trailer.get("/Info", {})
tail = b" QPDF " + b"".join(b" " + bytes(info[k]) for k in sorted(info.keys())
                             if isinstance(info[k], pikepdf.String))
t0 = int(datetime.datetime.fromisoformat(start).timestamp())
t1 = int(datetime.datetime.fromisoformat(end).timestamp())
for name in names:
    suffix = name.encode() + b" " + tail
    for t in range(t0, t1):
        if hashlib.md5(str(t).encode() + suffix).digest() == target:
            when = datetime.datetime.fromtimestamp(t, datetime.timezone.utc)
            print(f"MATCH  unix={t}  {when.isoformat()}  filename={name!r}")
            sys.exit(0)
print("no match in range for the given filename candidates")
