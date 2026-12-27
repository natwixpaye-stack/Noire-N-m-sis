import struct, sys, pathlib, tempfile
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent.parent/"tools"))
from inspect_nds import inspect
def _make_fake_nds(p):
    b=bytearray(0x4000)
    b[0:12]=b"BLACK NEMESIS\x00"[:12]; b[0x0C:0x10]=b"BNMF"
    # FNT/FAT
    struct.pack_into('<I',b,0x40,0x1000); struct.pack_into('<I',b,0x44,0x200)
    struct.pack_into('<I',b,0x48,0x2000); struct.pack_into('<I',b,0x4C,16)  # 2 fichiers FAT
    struct.pack_into('<II',b,0x2000,0x3000,0x3800); struct.pack_into('<II',b,0x2008,0x3800,0x3900)
    # table overlays ARM9 a 0x3000? non: 0x2800, 1 entree 32o
    struct.pack_into('<I',b,0x50,0x2800); struct.pack_into('<I',b,0x54,32)
    struct.pack_into('<IIIIIIII',b,0x2800,7,0x02000000,0x1000,0,0x100,0x120,42,1)
    p.write_bytes(bytes(b))
def test_inspect_fake_nds():
    with tempfile.TemporaryDirectory() as d:
        p=pathlib.Path(d)/"fake.nds"; _make_fake_nds(p)
        r=inspect(p)
        assert r["header"]["game_code"]=="BNMF"
        assert r["header"]["fat"]["entries"]==2
        assert r["header"]["fat"]["file_ranges_total"]==2
        ov=r["header"]["overlay_tables"]["arm9"]["entries"]
        assert len(ov)==1 and ov[0]["overlay_id"]==7 and ov[0]["file_id"]==42 and ov[0]["compressed"] is True
def test_inventory_classify():
    sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent.parent/"tools"))
    from inventory_bundle import classify
    assert classify("rom.nds")=="ROM_DS"
    assert classify("a/dialogue.txt")=="TEXT_SOURCE"
    assert classify("gfx/title.ncgr")=="DS_GRAPHICS"
    assert classify("music.sdat")=="AUDIO"
