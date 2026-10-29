#!/usr/bin/env python3
"""Export the two resume .docx sources to the PDFs the CV page serves.

    python tools/build-resume-pdfs.py

Sources live in docs/Resume/ and are the editable originals — Word documents,
because that is where Alex writes them. The site never reads those: the CV
page's picker links to the PDFs this writes into cv/.

Rerun it whenever a .docx changes, or the download will still be the old one.

Conversion is Microsoft Word itself, driven over COM from PowerShell, so the
PDF is byte-for-byte what Word's own "Save as PDF" produces — pagination,
kerning and all. That makes this script Windows + Word only. Without them,
export the two files from Word by hand and name them exactly as OUTPUTS says;
nothing else in the repo depends on this running.

Output names are lowercase kebab-case like everything else the page links to,
because the deploy target is case-sensitive and Windows is not. The nicer
capitalisation a recruiter ends up with in their downloads folder comes from
the `download` attribute in index.html, not from the file on disk.
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / 'docs' / 'Resume'
OUT = ROOT / 'cv'

# (source .docx, destination .pdf) — destination names are referenced by
# index.html, so renaming one here means editing the picker too.
OUTPUTS = [
    ('Alex_Obeid_Resume_General.docx', 'alex-obeid-cv-general.pdf'),
    ('Alex_Obeid_Resume_Motorsport.docx', 'alex-obeid-cv-motorsport.pdf'),
]

# wdExportFormatPDF, and optimise for print rather than screen: these get
# printed at least as often as they get read.
WD_EXPORT_FORMAT_PDF = 17
WD_EXPORT_OPTIMIZE_FOR_PRINT = 0

# One Word instance for the whole batch — starting it is most of the runtime.
# Documents open read-only so a copy already open in Word cannot be disturbed,
# and the try/finally is what stops a failed export leaving a headless WINWORD
# running with no window to close it from.
PS = r'''
$ErrorActionPreference = 'Stop'
$pairs = @(
{pairs}
)
$word = New-Object -ComObject Word.Application
$word.Visible = $false
$word.DisplayAlerts = 0
try {{
  foreach ($p in $pairs) {{
    $doc = $word.Documents.Open($p[0], $false, $true)
    try {{
      $doc.ExportAsFixedFormat($p[1], {fmt}, $false, {opt})
    }} finally {{
      $doc.Close($false)
    }}
    Write-Output ("ok " + $p[1])
  }}
}} finally {{
  $word.Quit()
  [void][System.Runtime.InteropServices.Marshal]::ReleaseComObject($word)
}}
'''


def main():
    missing = [name for name, _ in OUTPUTS if not (SRC / name).exists()]
    if missing:
        sys.exit('missing source(s) in docs/Resume: ' + ', '.join(missing))

    OUT.mkdir(exist_ok=True)

    # Single-quoted PowerShell literals, so the only escape that matters is the
    # doubled quote. These are absolute Windows paths: Word's COM interface
    # resolves a relative one against its own working directory, not ours.
    def lit(path):
        return "'" + str(path).replace("'", "''") + "'"

    pairs = ',\n'.join(
        '  @({}, {})'.format(lit(SRC / name), lit(OUT / pdf))
        for name, pdf in OUTPUTS
    )
    script = PS.format(
        pairs=pairs,
        fmt=WD_EXPORT_FORMAT_PDF,
        opt=WD_EXPORT_OPTIMIZE_FOR_PRINT,
    )

    proc = subprocess.run(
        ['powershell', '-NoProfile', '-NonInteractive', '-Command', script],
        capture_output=True, text=True,
    )
    if proc.returncode != 0:
        sys.stderr.write(proc.stdout + proc.stderr)
        sys.exit('Word export failed — is Microsoft Word installed?')

    for _, pdf in OUTPUTS:
        dest = OUT / pdf
        size = dest.stat().st_size if dest.exists() else 0
        if not size:
            sys.exit(f'{pdf} was not written')
        print(f'  cv/{pdf}  {size / 1024:.0f} KB')


if __name__ == '__main__':
    main()
