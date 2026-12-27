#!/usr/bin/env python3
"""
Inspection NDS (stdlib uniquement) — lit l'en-tête, FAT et tables d'overlays d'une ROM.
Ne modifie JAMAIS le fichier. Sortie JSON (inventaire) pour les rapports V1.4.
Usage: python3 inspect_nds.py ROM.nds [rapport.json]
Offsets d'en-tête NDS standard (voir gbatek): titre 0x00, code jeu 0x0C,
ARM9 0x20.., ARM7 0x30.., FNT 0x40, FAT 0x48, overlay ARM9 0x50, ARM7 0x58.
"""
import json, struct, sys, hashlib, pathlib
def sha256(path):
    h=hashlib.sha256()
    with open(path,'rb') as f:
        for chunk in iter(lambda:f.read(1024*1024),b''): h.update(chunk)
    return h.hexdigest()
def u32(b,o): return struct.unpack_from('<I',b,o)[0]
def inspect(path):
    data=pathlib.Path(path).read_bytes()
    if len(data)<0x200 or data[0x15B] not in (1,2,3):  # logo area sanity passthrough below
        pass
    title=data[0x00:0x0C].split(b'\x00')[0].decode('ascii','replace')
    code=data[0x0C:0x10].decode('ascii','replace')
    hdr={
      "title":title,"game_code":code,"maker":data[0x10:0x12].hex(),
      "device_capacity":data[0x13],
      "arm9":{"rom_offset":u32(data,0x20),"entry":u32(data,0x24),"ram_addr":u32(data,0x28),"size":u32(data,0x2C)},
      "arm7":{"rom_offset":u32(data,0x30),"entry":u32(data,0x34),"ram_addr":u32(data,0x38),"size":u32(data,0x3C)},
      "fnt":{"offset":u32(data,0x40),"size":u32(data,0x44)},
      "fat":{"offset":u32(data,0x48),"size":u32(data,0x4C),"entries":u32(data,0x4C)//8},
      "overlay_tables":{"size_bytes":0,"arm9":{"offset":u32(data,0x50),"size":u32(data,0x54)},"arm7":{"offset":u32(data,0x58),"size":u32(data,0x5C)}},
    }
    def parse_overlays(off,size):
        out=[]
        if off==0 or size==0 or off+size>len(data): return out
        for i in range(size//32):
            vals=struct.unpack_from('<IIIIIIII',data,off+i*32)
            out.append({"index":i,"overlay_id":vals[0],"ram_addr":hex(vals[1]),"ram_size":vals[2],"bss_size":vals[3],
                        "static_init_start":hex(vals[4]),"static_init_end":hex(vals[5]),"file_id":vals[6],"compressed":bool(vals[7]&1)})
        return out
    hdr["overlay_tables"]["arm9"]["entries"]=parse_overlays(u32(data,0x50),u32(data,0x54))
    hdr["overlay_tables"]["arm7"]["entries"]=parse_overlays(u32(data,0x58),u32(data,0x5C))
    hdr["overlay_tables"]["size_bytes"]=len(hdr["overlay_tables"]["arm9"]["entries"])+len(hdr["overlay_tables"]["arm7"]["entries"])
    # FAT: plages fichiers internes (start/end offsets ROM)
    fat=[]; fo,fs=u32(data,0x48),u32(data,0x4C)
    if fo and fs and fo+fs<=len(data):
        for i in range(fs//8):
            s,e=struct.unpack_from('<II',data,fo+i*8); fat.append({"file_id":i,"start":s,"end":e,"size":e-s})
    hdr["fat"]["file_ranges_sample"]=fat[:20]
    hdr["fat"]["file_ranges_total"] = len(fat)
    return {"file":str(path),"size":len(data),"sha256":sha256(path),"header":hdr}
def main():
    if len(sys.argv)<2: sys.exit("usage: inspect_nds.py ROM.nds [out.json]")
    r=inspect(sys.argv[1]); txt=json.dumps(r,ensure_ascii=False,indent=2)
    if len(sys.argv)>2: pathlib.Path(sys.argv[2]).write_text(txt,encoding='utf-8'); print(f"rapport -> {sys.argv[2]}")
    else: print(txt)
if __name__=="__main__": main()
