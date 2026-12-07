"""Structural triage of a PDF: metadata vs. structure."""
import sys, re, hashlib, pikepdf
for path in sys.argv[1:]:
    raw = open(path, "rb").read()
    pdf = pikepdf.open(path)
    ids = [bytes(x).hex() for x in pdf.trailer.get("/ID", [])]
    print(f"== {path}")
    print(f"  sha256        {hashlib.sha256(raw).hexdigest()}")
    for k in ("/Producer", "/CreationDate", "/ModDate"):
        print(f"  {k[1:]:<13} {pdf.docinfo.get(k)}")
    print(f"  XMP stream    {'yes' if '/Metadata' in pdf.Root else 'no'}")
    print(f"  %%EOF count   {raw.count(b'%%EOF')}   (>1 = incremental update)")
    print(f"  header bytes  {raw[:20]!r}")
    print(f"  /ID[0]        {ids[0] if ids else None}")
    print(f"  /ID[1]        {ids[1] if ids else None}   ({'equal' if ids and ids[0]==ids[1] else 'DIFFERENT -> rewritten'})")
    print(f"  Root / Info   {pdf.Root.objgen} / {pdf.trailer.Info.objgen}")
    tr = re.findall(rb"trailer\s*<<.{0,60}", raw, re.S)
    print(f"  trailer       {tr[-1][:60]!r}" if tr else "  trailer       (xref stream)")
