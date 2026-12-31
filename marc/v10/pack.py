from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
import sys
out=Path(sys.argv[1]) if len(sys.argv)>1 else Path('Marc-Office.zip')
with ZipFile(out,'w',ZIP_DEFLATED) as z:
 for pat in ['*.md','*.csv','*.png','Phase*/*.3mf']:
  for p in sorted(Path('.').glob(pat)):z.write(p)
