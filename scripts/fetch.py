"""Fetch with no personal identifiers; validate workbook before replacing the archive."""
import hashlib
import io
import json
from datetime import datetime,timezone
from pathlib import Path
from urllib.request import urlopen
import openpyxl
from build import SOURCE,ROOT
with urlopen(SOURCE,timeout=60) as response:
    blob=response.read()
assert blob.startswith(b'PK'), 'Expected XLSX, not an error page'
workbook=openpyxl.load_workbook(io.BytesIO(blob),data_only=True)
assert '1967 to 2025' in workbook.active.cell(2,1).value, 'New vintage: review dollar base, metadata and tests before replacing snapshot'
if (ROOT/'archive/h01ar.xlsx').exists() and (ROOT/'archive/h01ar.xlsx').read_bytes()==blob and (ROOT/'archive/manifest.json').exists():
    print('Source bytes unchanged; preserving snapshot manifest')
    raise SystemExit(0)
(ROOT/'archive/h01ar.xlsx').write_bytes(blob)
(ROOT/'archive/manifest.json').write_text(json.dumps({'url':SOURCE,'retrieved':datetime.now(timezone.utc).isoformat(),'sha256':hashlib.sha256(blob).hexdigest(),'bytes':len(blob),'dollar_base':2025},indent=2)+'\n')
print(f'Archived {len(blob)} bytes')
