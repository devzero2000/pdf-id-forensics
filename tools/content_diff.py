"""Diff decoded page content streams of two PDFs, operator by operator."""
import sys, difflib, pikepdf
a, b = pikepdf.open(sys.argv[1]), pikepdf.open(sys.argv[2])
def ops(page):
    return [pikepdf.unparse_content_stream([(o, op)]).decode("latin-1")
            for o, op in pikepdf.parse_content_stream(page)]
for n, (pa, pb) in enumerate(zip(a.pages, b.pages), 1):
    for line in difflib.unified_diff(ops(pa), ops(pb), f"{sys.argv[1]} p{n}", f"{sys.argv[2]} p{n}", n=0, lineterm=""):
        print(line)
