#!/bin/sh
# Technique A: qpdf QDF mode + text editor (sed) + fix-qdf + qpdf
set -e
IN="$1"; OUT="$2"
qpdf --qdf --object-streams=disable "$IN" work.qdf.pdf
sed -e 's|(Date of issue: 06/08/2002,)|(Date of issue: 07/08/2002,)|' \
    -e 's|(Member: Jane Example, no. 0042, Date of issue: 06/08/2002)|(Member: Jane Example, no. 0042, Date of issue: 07/08/2002)|' \
    -e 's|(Membership status: activ, in good standing)|(Membership status: active, in good standing)|' \
    work.qdf.pdf > work.edited.pdf
fix-qdf work.edited.pdf > work.fixed.pdf
qpdf work.fixed.pdf "$OUT"
rm -f work.qdf.pdf work.edited.pdf work.fixed.pdf
