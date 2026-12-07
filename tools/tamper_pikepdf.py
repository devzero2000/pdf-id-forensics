"""Technique B: rewrite text operands with pikepdf; /Info is never touched."""
import sys, pikepdf
SUBST = {b"Date of issue: 06/08/2002,": b"Date of issue: 07/08/2002,",
         b"Member: Jane Example, no. 0042, Date of issue: 06/08/2002":
             b"Member: Jane Example, no. 0042, Date of issue: 07/08/2002",
         b"Membership status: activ, in good standing": b"Membership status: active, in good standing"}
pdf = pikepdf.open(sys.argv[1])
for page in pdf.pages:
    ops = []
    for operands, op in pikepdf.parse_content_stream(page):
        operands = [pikepdf.String(SUBST.get(bytes(o), bytes(o))) if isinstance(o, pikepdf.String) else o
                    for o in operands]
        ops.append((operands, op))
    page.Contents = pdf.make_stream(pikepdf.unparse_content_stream(ops))
pdf.save(sys.argv[2])
