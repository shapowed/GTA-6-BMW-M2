"""python install.py check|install|undo   M2 logo sheet with white BMW letters, or the v9 sheet back. Goes on top of v10 (plate)."""
import sys,os,shutil,hashlib,subprocess
from pathlib import Path
H=Path(__file__).resolve().parent;N='ffff6a96d0f4126d.dgtex';L=Path(os.environ['LOCALAPPDATA'])/'VODKA/mods/textures/VI-Workshop'/N;OLD=H.parent/'v9-2026-12-25/install/mods/textures/VI-Workshop'/N
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();state='white letters' if h(L)==h(H/N) else 'v9 sheet' if h(L)==h(OLD) else 'unknown';print('installed now:',state)
a=sys.argv[1] if len(sys.argv)>1 else 'check'
if a!='check':
    assert a in('install','undo');assert 'vodka' not in subprocess.run(['tasklist'],capture_output=True,text=True).stdout.lower(),'close the game and the launcher first';assert state!='unknown','an unknown file is in place: nothing changed'
    S=H/N if a=='install' else OLD;shutil.copyfile(S,L);assert h(L)==h(S);print(a,'done, hash matches')
