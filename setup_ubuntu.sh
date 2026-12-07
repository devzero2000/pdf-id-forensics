#!/bin/sh
# Lab setup on Ubuntu 26.04 LTS: system tools + Python virtual environment
set -e
sudo apt update
sudo apt install -y python3-venv qpdf poppler-utils libimage-exiftool-perl
python3 -m venv .venv
. .venv/bin/activate
pip install -r requirements.txt
python -c "import pikepdf, reportlab, pypdf; print('pikepdf', pikepdf.__version__, 'libqpdf', pikepdf.__libqpdf_version__, 'reportlab', reportlab.Version, 'pypdf', pypdf.__version__)"
qpdf --version | head -1
pdfinfo -v 2>&1 | head -1
echo "exiftool $(exiftool -ver)"
