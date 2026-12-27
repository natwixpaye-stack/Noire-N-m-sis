import json, pathlib, subprocess, sys
root=pathlib.Path(__file__).resolve().parent.parent
def test_validator():
    r=subprocess.run([sys.executable,str(root/"tools/validate_localization.py")],capture_output=True,text=True)
    assert r.returncode==0, r.stdout+r.stderr
def test_titles():
    d=json.loads((root/"localization/languages.json").read_text(encoding="utf-8"))
    t={l["code"]:l["title"] for l in d["languages"]}
    assert t["en"]=="POKÉMON BLACK: NÉMÉSIS" and "NOIR" not in t["en"]
    assert t["fr"]=="POKÉMON NOIR : NÉMÉSIS"
    assert len(t)==10
def test_animation_params_shared():
    p=json.loads((root/"tools/title_animation_params.json").read_text(encoding="utf-8"))["shared_for_both_sequences"]
    assert p["loop_period_frames"]*p["bg_scroll_px_per_frame"]==256  # boucle sans saut
    assert p["pentagon_luminance_delta_top_bottom_max"]<=0.05
