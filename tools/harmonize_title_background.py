#!/usr/bin/env python3
"""
Harmonisation titre V1.4 — s'applique à des frames EXPORTÉES (PNG) des deux séquences
(Reshiram + Pokémon noir) une fois extraites de la ROM V1.3. Ne touche jamais la ROM.

Usage:
  python3 harmonize_title_background.py in_dir out_dir [--check]
  - Égalise la luminance moyenne par bande (haut vs bas) des pentagones (delta <=5%).
  - Ne déplace aucun pixel (aucun tremblement introduit) : seulement un gain multiplicatif
    par ligne, lissé verticalement (anti-scintillement).
  - --check : rapporte l'écart haut/bas AVANT/APRÈS sans écrire.
Requiert Pillow. Limite DS : travailler en 256x192 par écran, palettes 15-bit après ré-export.
"""
import sys, pathlib
try:
    from PIL import Image
except ImportError:
    sys.exit("Pillow requis: pip install pillow")
def band_gap(im):
    g=im.convert("L"); w,h=g.size; px=g.load()
    masses=[]
    for y0,y1 in [(0,h//2),(h//2,h)]:
        s=n=0
        for y in range(y0,y1):
            for x in range(0,w,4):
                s+=px[x,y]; n+=1
        masses.append(s/max(n,1))
    return masses  # [top,bottom]
def harmonize(im):
    top,bottom=band_gap(im); target=(top+bottom)/2 or 1
    w,h=im.size; out=im.convert("RGB"); px=out.load()
    gains=[]
    for y in range(h):
        region_top = y < h//2
        base = top if region_top else bottom
        gains.append(target/base if base else 1.0)
    # lissage vertical (fenêtre 16px) pour éviter tout scintillement aux frontières
    smooth=[]
    for i in range(h):
        lo=max(0,i-8); hi=min(h,i+9); smooth.append(sum(gains[lo:hi])/(hi-lo))
    for y in range(h):
        gg=max(0.85,min(1.18,smooth[y]))
        for x in range(w):
            r,g,b=px[x,y]; px[x,y]=(min(255,int(r*gg)),min(255,int(g*gg)),min(255,int(b*gg)))
    return out
def main():
    if len(sys.argv)<3: sys.exit(__doc__)
    src=pathlib.Path(sys.argv[1]); dst=pathlib.Path(sys.argv[2]); check="--check" in sys.argv
    dst.mkdir(parents=True,exist_ok=True)
    for p in sorted(src.glob("*.png")):
        im=Image.open(p); t,b=band_gap(im)
        if check:
            print(f"{p.name}: top={t:.1f} bottom={b:.1f} delta={abs(t-b)/max((t+b)/2,1):.1%}")
        else:
            out=harmonize(im); t2,b2=band_gap(out)
            out.save(dst/p.name)
            print(f"{p.name}: delta avant={abs(t-b)/max((t+b)/2,1):.1%} -> apres={abs(t2-b2)/max((t2+b2)/2,1):.1%}")
if __name__=="__main__": main()
