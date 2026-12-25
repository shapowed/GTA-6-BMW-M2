"""python install.py check|install|undo   M2 with the game's own rear plate: three files over v9, or v9 back."""
import sys,shutil,hashlib,subprocess
from pathlib import Path
H=Path(__file__).parent;import os
L=Path(os.environ['LOCALAPPDATA'])/'VODKA/mods/stream/m2_cypher';F=('cypher.zft','cypher_hi.zft','cypher_mid.zft');h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
V9=next(p for p in (H.parent/'v9-2026-12-25').rglob('cypher.zft') if (p.parent/'cypher_hi.zft').exists()).parent
state=['v10' if h(L/f)==h(H/f) else 'v9' if h(L/f)==h(V9/f) else 'unknown' for f in F];print('installed now:',state,'v9 copy:',V9)
a=sys.argv[1] if len(sys.argv)>1 else 'check'
if a!='check':
    run=subprocess.run(['tasklist'],capture_output=True,text=True).stdout.lower();assert 'vodka' not in run,'close the game and the launcher first';assert 'unknown' not in state,'an unknown file is in place: nothing changed'
    S=H if a=='install' else V9
    for f in F:shutil.copyfile(S/f,L/f);assert h(L/f)==h(S/f)
    print('now',a,'done, hashes match')
