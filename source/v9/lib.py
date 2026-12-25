import struct,numpy as np,sys,re;sys.path.insert(0,'C:/Users/YOURNAME/Desktop/Output/CarMods/M2-G87-Cypher/v8-2026-12-24/checks')
from pathlib import Path
from reader import read
BASE=134320
def joaat(s):
    h=0
    for c in s.encode():h=((h+c)*1025)&0xffffffff;h^=h>>6
    h=(h*9)&0xffffffff;return ((h^(h>>11))*32769)&0xffffffff
STRIPS=['drlight_lf','drlight_rf','drlight_mf','drlight_mf2','indicator_lf','indicator_rf','indicator_lr','indicator_rr','taillight_l','taillight_r','taillight_m','taillight_m1']
NAMES=STRIPS+['headlight_l','headlight_r','headlight_hi_l','headlight_hi_r','brakelight_m','reversinglight_l','reversinglight_r','drlight_mf1','drlight_mf3','indicator_lm','indicator_rm','indicator_lr1','indicator_rr1','platelight','platelight1','interiorlight','doorlight_lf','doorlight_rf','bootlight_rs','marker_fs','marker_fs1']
def bankrows(d):
    # the Cypher's two banks: control byte array of 16 then 16 rows
    out={}
    for o in range(164600,167200,8):
        c=d[o:o+16];u=[i for i in range(16) if c[i]<128]
        if len(u)<4 or any(c[i]!=128 for i in range(16) if i not in u):continue
        E=[(struct.unpack_from('<I',d,o+16+16*i)[0],)+struct.unpack_from('<4H',d,o+24+16*i)+(o+16+16*i,) for i in u]
        if all((e[0]&127)==c[i] for e,i in zip(E,u)):
            k={joaat(n):n for n in NAMES}
            out[o]={k.get(e[0],hex(e[0])):e[1:] for e in E}
    return out
def checksum(d):
    h=0x3fac7125;n=len(d)
    for i,b in enumerate(d):
        b=0 if n-12<=i<n-4 else (b-256 if b>127 else b)
        h=((h+b)*1025)&0xffffffff;h^=h>>6
    h=(h*9)&0xffffffff;return ((h^(h>>11))*32769)&0xffffffff
