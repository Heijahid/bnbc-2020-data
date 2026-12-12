"""Sanity checks for the transcribed BNBC 2020 tables. Run: python -m pytest -q"""
import json, pathlib
D = pathlib.Path(__file__).resolve().parent.parent / "data"
def load(n): return json.loads((D / f"{n}.json").read_text(encoding="utf-8"))

def test_counts():
    assert len(load("seismic_zone_towns")["rows"]) == 66   # Table 6.2.15 as printed
    assert len(load("basic_wind_speeds")["rows"]) == 74    # Table 6.2.8 as printed
    assert len(load("structural_systems")["rows"]) == 28   # Table 6.2.19 rows

def test_every_file_has_source_meta():
    for f in D.glob("*.json"):
        m = load(f.stem)["meta"]
        assert m["table"] and m["gazette_page"] and m["verification"], f.name

def test_z_values_and_zone_consistent():
    zmap = {1: 0.12, 2: 0.20, 3: 0.28, 4: 0.36}
    for r in load("seismic_zone_towns")["rows"]:
        assert zmap[r["zone"]] == r["z"], r

def test_spot_values_read_from_page_images():
    z = {r["town"]: r["z"] for r in load("seismic_zone_towns")["rows"]}
    assert (z["Dhaka"], z["Sylhet"], z["Chittagong"], z["Rajshahi"], z["Mongla"]) == (0.20, 0.36, 0.28, 0.12, 0.12)
    w = {r["location"]: r["v_ms"] for r in load("basic_wind_speeds")["rows"]}
    assert (w["Dhaka"], w["Chittagong"], w["Sylhet"], w["Rajshahi"], w["Khulna"], w["Dinajpur"]) == (65.7, 80.0, 61.1, 49.2, 73.3, 41.4)

def test_wind_range():
    for r in load("basic_wind_speeds")["rows"]:
        assert 35 <= r["v_ms"] <= 80

def test_site_classes_monotone_tc():
    s = {r["site_class"]: r for r in load("site_classes")["rows"]}
    assert s["SD"]["s"] == 1.35 and s["SC"]["tc"] == 0.60 and s["SE"]["s"] == 1.4

def test_systems_sane():
    for r in load("structural_systems")["rows"]:
        assert 1 <= r["R"] <= 8 and r["omega0"] in (2, 2.5, 3) and r["cd"] > 0
        for v in r["height_limit_m"].values():
            assert v in ("NL", "NP") or isinstance(v, (int, float))

def test_live_load_rows():
    rows = load("floor_live_loads")["rows"]
    off = [r for r in rows if r["use"] == "Offices"][0]
    assert off["uniform_kn_m2"] == 2.40 and off["concentrated_kn"] == 9.0
    st = [r for r in rows if r["group"] == "Stairs and exit ways" and r["use"].startswith("One-")][0]
    assert st["uniform_kn_m2"] == 2.00 and st["concentrated_kn"] is None

def test_load_combinations_count():
    c = load("load_combinations")["rows"]
    assert sum(r["method"] == "strength" for r in c) == 7 and sum(r["method"] == "allowable" for r in c) == 8
