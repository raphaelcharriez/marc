from pathlib import Path
p=Path(__file__).parent
s=(p/'build.py').read_text().split("shot('Closer'")[0]
exec(s.replace("base/'scene'","v/'v7/scene'").replace("base/'rocker'","v/'v7/rocker'").replace("shot('Ivory'","shot('OriginalV7'").replace('311,True','311,False'))
