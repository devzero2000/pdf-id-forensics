# pdf-id-forensics

Companion material for the article "When the Metadata Lies: Recovering the Real Edit Time of a Tampered PDF".

All specimen files are fictional and were created for demonstration purposes.

Article: https://medium.com/@pinto.elia

## Setup (Ubuntu 26.04 LTS)

    sh setup_ubuntu.sh          # apt: qpdf, poppler-utils, exiftool; venv: pikepdf, reportlab, pypdf
    . .venv/bin/activate

| Tool | Language | Install | Used for |
|------|----------|---------|----------|
| pdfinfo (Poppler) | C++ | apt: poppler-utils | /Info dates, producer |
| exiftool | Perl | apt: libimage-exiftool-perl | full metadata dump (/Info, XMP) |
| qpdf, fix-qdf | C++ | apt: qpdf | technique A, trailer inspection |
| pypdf | Python | pip (venv) | metadata cross-check |
| pikepdf | Python on libqpdf | pip (venv) | technique B, analysis scripts |
| ReportLab | Python | pip (venv) | building the specimen |

## Contents

- `tools/make_specimen.py` - builds a back-dated fictional specimen dated 10 August 2002 (ReportLab)
- `tools/tamper_qpdf.sh` - technique A: qpdf QDF mode + text edit + fix-qdf
- `tools/tamper_pikepdf.py` - technique B: content-stream rewrite with pikepdf
- `tools/pdf_triage.py` - structural triage (metadata vs. structure, /ID, writer fingerprint)
- `tools/content_diff.py` - operator-level diff of decoded page content
- `tools/qpdf_id_time.py` - recovers the save time hidden in /ID[1] of libqpdf-written files
- `specimens/` - original and tampered specimens, with SHA-256 checksums

## Reproduce

    cd specimens
    sha256sum -c SHA256SUMS
    pdfinfo specimen_tampered_pikepdf.pdf
    python ../tools/pdf_triage.py *.pdf
    python ../tools/content_diff.py specimen_original.pdf specimen_tampered_pikepdf.pdf
    python ../tools/qpdf_id_time.py specimen_tampered_pikepdf.pdf \
        2026-01-01T00:00:00+00:00 2026-12-08T00:00:00+00:00
    # -> MATCH unix=1796644355 2026-12-07T11:52:35+00:00 filename='custom pipeline'
    python ../tools/qpdf_id_time.py specimen_tampered_qpdf.pdf \
        2026-01-01T00:00:00+00:00 2026-12-08T00:00:00+00:00 specimen_tampered_qpdf.pdf
    # -> MATCH unix=1796644353 2026-12-07T11:52:33+00:00 filename='specimen_tampered_qpdf.pdf'

## Regenerating the tampered specimens

qpdf and pikepdf write the current clock time into /ID[1] (hashed together
with the output filename and the /Info strings, not the page content), so the
tampered specimens were regenerated under a faked clock set to the instants
reported in the article. To reproduce them
without touching the system clock, use `faketime` (apt: faketime) and run from
`specimens/` (the qpdf output filename is part of the /ID hash):

    cd specimens
    FAKETIME_DISABLE_SHM=1 TZ=UTC faketime -f '2026-12-07 11:52:33' \
        sh ../tools/tamper_qpdf.sh specimen_original.pdf specimen_tampered_qpdf.pdf
    FAKETIME_DISABLE_SHM=1 TZ=UTC faketime -f '2026-12-07 11:52:35' \
        python ../tools/tamper_pikepdf.py specimen_original.pdf specimen_tampered_pikepdf.pdf

`FAKETIME_DISABLE_SHM=1` is needed: without it the qpdf binary hangs at startup
under faketime (libfaketime 0.9.10, Ubuntu 26.04).

- Both tampered specimens are reproduced byte-for-byte (match SHA256SUMS)
  with the versions listed below.
- With a different pikepdf build, compression may differ by a few bytes,
  changing the SHA-256 of the pikepdf specimen even though /ID and text stay
  the same.
- `make_specimen.py` fakes its own clock (no faketime needed), but the elapsed
  run time leaks into its dates and /ID, so `specimen_original.pdf` is not
  reproduced byte-for-byte; the committed file is the reference.

Tested on Ubuntu 26.04.1 LTS with qpdf 12.3.2, pdfinfo 26.01.0, exiftool 13.50,
pikepdf 10.16.0 (libqpdf 12.4.2), ReportLab 5.0.1, pypdf 7.3.0, Python 3.14.4.

## License

See [LICENSE](LICENSE).
