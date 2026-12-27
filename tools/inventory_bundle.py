#!/usr/bin/env python3
"""
Inventaire d'un bundle V1.3 (ZIP Drive) SANS embarquer la ROM dans les rapports.
- Liste chaque entrée (nom, taille), classe par rôle DS/projet.
- SHA-256 uniquement des fichiers texte-candidats <= 5 Mio (sources a traduire).
- Ne produit JAMAIS de copie .nds/.zip dans la sortie.
Usage: python3 inventory_bundle.py bundle.zip rapport.json
"""
import hashlib, json, pathlib, sys, zipfile
TEXT_EXT={'.txt','.json','.csv','.md','.po','.xml','.ini','.lua','.py','.scr','.txt_jp'}
GRAPHICS_EXT={'.ncgr','.nclr','.nscr','.nsbmd','.narc','.nanr','.nsbca','.nsbta'}
def classify(name):
    low=name.lower()
    ext=pathlib.PurePosixPath(low).suffix
    if ext=='.nds': return 'ROM_DS'
    if ext in TEXT_EXT: return 'TEXT_SOURCE'
    if ext in GRAPHICS_EXT: return 'DS_GRAPHICS'
    if ext=='.sdat' or ext in {'.mp3','.wav','.ogg','.m4a'}: return 'AUDIO'
    if ext in {'.mp4','.mov','.avi','.mkv','.png','.jpg','.jpeg','.gif'}: return 'CAPTURE_OR_IMAGE'
    if ext=='.zip' or ext=='.7z': return 'INNER_ARCHIVE'
    return 'OTHER'
def main():
    if len(sys.argv)<3: sys.exit("usage: inventory_bundle.py bundle.zip rapport.json")
    src=pathlib.Path(sys.argv[1]); out=[]
    by_class={}
    with zipfile.ZipFile(src) as z:
        for info in z.infolist():
            if info.is_dir(): continue
            cls=classify(info.filename)
            by_class[cls]=by_class.get(cls,0)+1
            entry={"path":info.filename,"size":info.file_size,"compressed_size":info.compress_size,"class":cls}
            if cls=='TEXT_SOURCE' and info.file_size<=5*1024*1024:
                h=hashlib.sha256()
                with z.open(info) as f:
                    for chunk in iter(lambda:f.read(65536),b''): h.update(chunk)
                entry["sha256"]=h.hexdigest()
            out.append(entry)
    report={"bundle":str(src),"bundle_size":src.stat().st_size,"entries":len(out),"by_class":by_class,"files":out,
            "note":"Aucune ROM/audio embarque: uniquement metadonnees + SHA256 des sources texte <=5Mio."}
    pathlib.Path(sys.argv[2]).write_text(json.dumps(report,ensure_ascii=False,indent=2),encoding='utf-8')
    print(f"{len(out)} fichiers, classes={by_class} -> {sys.argv[2]}")
if __name__=="__main__": main()
