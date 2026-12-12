# NOTE: reference script from the author's workspace (paths are not portable). Needs the BNBC PDF text as input. Data in ../data was checked against the page images.
import json, re, os
OUT = "../data"
text = open("/home/claude/bnbc/full.txt", encoding="utf-8", errors="replace").read()
SRC = "Bangladesh National Building Code (BNBC) 2020, Part 6, Chapter 2"

def meta(table, title, page, verification, chapter=None):
    return {"table": table, "title": title, "source": chapter or SRC, "gazette_page": page, "verification": verification}
def dump(name, m, rows):
    with open(f"{OUT}/{name}.json", "w", encoding="utf-8") as f:
        json.dump({"meta": m, "rows": rows}, f, ensure_ascii=False, indent=1)
    print(name, len(rows))

IMG = "checked against the page image"
TXT = "extracted from the PDF text layer and read against the page image"

# ---- seismic towns (Table 6.2.15)
seg = text[text.index("Table 6.2.15: Seismic Zone Coefficient Z"):text.index("Figure 6.2.25 Typical shape")]
seg = seg.split("\n", 1)[1]
pairs = re.findall(r"([A-Z][A-Za-z'’\. ]*?[a-z])\s+(0\.\d\d)", seg)
zone_of = {0.12: 1, 0.20: 2, 0.28: 3, 0.36: 4}
towns = [{"town": n.replace("’", "'").strip(), "z": float(z), "zone": zone_of[float(z)]} for n, z in pairs]
towns.sort(key=lambda r: r["town"])
dump("seismic_zone_towns", meta("6.2.15", "Seismic zone coefficient Z for some important towns of Bangladesh", 3196, TXT), towns)

dump("seismic_zones", meta("6.2.14", "Description of seismic zones", 3196, IMG), [
 {"zone": 1, "z": 0.12, "intensity": "Low", "locations": "Southwestern part including Barisal, Khulna, Jessore, Rajshahi"},
 {"zone": 2, "z": 0.20, "intensity": "Moderate", "locations": "Lower Central and Northwestern part including Noakhali, Dhaka, Pabna, Dinajpur, as well as Southwestern corner including Sundarbans"},
 {"zone": 3, "z": 0.28, "intensity": "Severe", "locations": "Upper Central and Northwestern part including Brahmanbaria, Sirajganj, Rangpur"},
 {"zone": 4, "z": 0.36, "intensity": "Very Severe", "locations": "Northeastern part including Sylhet, Mymensingh, Kurigram"}])

dump("site_classes", meta("6.2.16", "Site dependent soil factor and parameters defining the elastic response spectrum", 3197, IMG), [
 {"site_class": "SA", "s": 1.0, "tb": 0.15, "tc": 0.40, "td": 2.0},
 {"site_class": "SB", "s": 1.2, "tb": 0.15, "tc": 0.50, "td": 2.0},
 {"site_class": "SC", "s": 1.15, "tb": 0.20, "tc": 0.60, "td": 2.0},
 {"site_class": "SD", "s": 1.35, "tb": 0.20, "tc": 0.80, "td": 2.0},
 {"site_class": "SE", "s": 1.4, "tb": 0.15, "tc": 0.50, "td": 2.0}])

dump("seismic_importance_factors", meta("6.2.17", "Importance factors for buildings and structures for earthquake design", 3197, IMG), [
 {"occupancy_category": "I", "i": 1.00}, {"occupancy_category": "II", "i": 1.00},
 {"occupancy_category": "III", "i": 1.25}, {"occupancy_category": "IV", "i": 1.50}])

sdc = {"SA": ["B","C","C","D","C","D","D","D"], "SB": ["B","C","D","D","C","D","D","D"],
       "SC": ["B","C","D","D","C","D","D","D"], "SD": ["C","D","D","D","D","D","D","D"],
       "SE_S1_S2": ["D"]*8}
rows = []
for sc, v in sdc.items():
    rows.append({"site_class": sc, "occupancy_I_II_III": {"zone1": v[0], "zone2": v[1], "zone3": v[2], "zone4": v[3]},
                 "occupancy_IV": {"zone1": v[4], "zone2": v[5], "zone3": v[6], "zone4": v[7]}})
dump("seismic_design_category", meta("6.2.18", "Seismic design category of buildings", 3198, IMG), rows)

# ---- Table 6.2.19
S = []
def sysrow(g, name, R, om, cd, b, c, d): S.append({"group": g, "system": name, "R": R, "omega0": om, "cd": cd, "height_limit_m": {"B": b, "C": c, "D": d}})
A="A. Bearing wall systems (no frame)"
sysrow(A,"Special reinforced concrete shear walls",5,2.5,5,"NL","NL",50)
sysrow(A,"Ordinary reinforced concrete shear walls",4,2.5,4,"NL","NL","NP")
sysrow(A,"Ordinary reinforced masonry shear walls",2,2.5,1.75,"NL",50,"NP")
sysrow(A,"Ordinary plain masonry shear walls",1.5,2.5,1.25,18,"NP","NP")
B="B. Building frame systems (with bracing or shear wall)"
sysrow(B,"Steel eccentrically braced frames, moment resisting connections at columns away from links",8,2,4,"NL","NL",50)
sysrow(B,"Steel eccentrically braced frames, non-moment-resisting connections at columns away from links",7,2,4,"NL","NL",50)
sysrow(B,"Special steel concentrically braced frames",6,2,5,"NL","NL",50)
sysrow(B,"Ordinary steel concentrically braced frames",3.25,2,3.25,"NL","NL",11)
sysrow(B,"Special reinforced concrete shear walls",6,2.5,5,"NL","NL",50)
sysrow(B,"Ordinary reinforced concrete shear walls",5,2.5,4.25,"NL","NL","NP")
sysrow(B,"Ordinary reinforced masonry shear walls",2,2.5,2,"NL",50,"NP")
sysrow(B,"Ordinary plain masonry shear walls",1.5,2.5,1.25,18,"NP","NP")
C="C. Moment resisting frame systems (no shear wall)"
sysrow(C,"Special steel moment frames",8,3,5.5,"NL","NL","NL")
sysrow(C,"Intermediate steel moment frames",4.5,3,4,"NL","NL",35)
sysrow(C,"Ordinary steel moment frames",3.5,3,3,"NL","NL","NP")
sysrow(C,"Special reinforced concrete moment frames",8,3,5.5,"NL","NL","NL")
sysrow(C,"Intermediate reinforced concrete moment frames",5,3,4.5,"NL","NL","NP")
sysrow(C,"Ordinary reinforced concrete moment frames",3,3,2.5,"NL","NP","NP")
D="D. Dual systems: special moment frames capable of resisting at least 25% of prescribed seismic forces (with bracing or shear wall)"
sysrow(D,"Steel eccentrically braced frames",8,2.5,4,"NL","NL","NL")
sysrow(D,"Special steel concentrically braced frames",7,2.5,5.5,"NL","NL","NL")
sysrow(D,"Special reinforced concrete shear walls",7,2.5,5.5,"NL","NL","NL")
sysrow(D,"Ordinary reinforced concrete shear walls",6,2.5,5,"NL","NL","NP")
E="E. Dual systems: intermediate moment frames capable of resisting at least 25% of prescribed seismic forces (with bracing or shear wall)"
sysrow(E,"Special steel concentrically braced frames",6,2.5,5,"NL","NL",11)
sysrow(E,"Special reinforced concrete shear walls",6.5,2.5,5,"NL","NL",50)
sysrow(E,"Ordinary reinforced masonry shear walls",3,3,3,"NL",50,"NP")
sysrow(E,"Ordinary reinforced concrete shear walls",5.5,2.5,4.5,"NL","NL","NP")
sysrow("F. Dual shear wall-frame system","Ordinary reinforced concrete moment frames and ordinary reinforced concrete shear walls",4.5,2.5,4,"NL","NP","NP")
sysrow("G. Steel systems not specifically detailed for seismic resistance","Steel systems not specifically detailed for seismic resistance",3,3,3,"NL","NL","NP")
for i, r in enumerate(S): r["id"] = i
m = meta("6.2.19", "Response reduction factor R, system overstrength factor, deflection amplification factor Cd and height limitations", 3202, IMG)
m["notes"] = "Height limit in metres per seismic design category; NL = no height restriction, NP = not permitted. Page 3202-3205."
dump("structural_systems", m, S)

dump("period_coefficients", meta("6.2.20", "Values of coefficients Ct and m to estimate approximate period T = Ct * hn^m (Eq. 6.2.38)", 3209, "extracted from the PDF text layer; values agree with the standard ASCE 7 coefficients"), [
 {"id": "concrete_mrf", "structure_type": "Concrete moment-resisting frames", "ct": 0.0466, "m": 0.9},
 {"id": "steel_mrf", "structure_type": "Steel moment-resisting frames", "ct": 0.0724, "m": 0.8},
 {"id": "steel_ebf", "structure_type": "Eccentrically braced steel frame", "ct": 0.0731, "m": 0.75},
 {"id": "other", "structure_type": "All other structural systems", "ct": 0.0488, "m": 0.75}])

dump("occupancy_categories", meta("6.1.1", "Occupancy category of buildings and other structures (condensed paraphrase, see the Code for the full text)", "3061-3062", "paraphrased from the text layer", "Bangladesh National Building Code (BNBC) 2020, Part 6, Chapter 1"), [
 {"category": "I", "summary": "Low hazard to human life if they fail: agricultural facilities, certain temporary facilities, minor storage facilities."},
 {"category": "II", "summary": "All buildings and structures not listed in categories I, III and IV."},
 {"category": "III", "summary": "Substantial hazard to life if they fail: more than 300 people congregating in one area; day care for more than 150; elementary/secondary school for more than 250; college or adult education for more than 500; healthcare with 50 or more resident patients but no surgery or emergency treatment; jails and detention facilities. Also facilities with big economic or disruption impact (power generating stations, water treatment, sewage treatment, telecommunication centres) and facilities holding enough toxic or explosive substances to endanger the public."},
 {"category": "IV", "summary": "Essential facilities: hospitals with surgery or emergency treatment; fire, rescue, ambulance and police stations; designated emergency shelters and operation centres; power stations and utilities needed in an emergency; aviation control towers; water storage and pump structures for fire suppression; critical national defence buildings; and structures with highly toxic substances above a threshold set by the authority."}])

# ---- wind speeds
seg = text[text.index("Table 6.2.8: Basic Wind Speeds"):text.index("Open Structures: Trussed Tower")]
seg = seg.split("\n", 2)[2]
pairs = re.findall(r"([A-Z][A-Za-z'’\. ]*?)\s+(\d{2}\.\d)(?=\s|$)", seg)
wind = [{"location": n.replace("’", "'").strip(), "v_ms": float(v)} for n, v in pairs]
wind.sort(key=lambda r: r["location"])
dump("basic_wind_speeds", meta("6.2.8", "Basic wind speeds V (3-second gust at 10 m, m/s) for selected locations in Bangladesh", 3181, TXT), wind)

dump("wind_importance_factors", meta("6.2.9", "Importance factor I (wind loads)", 3182, "extracted from the PDF text layer"), [
 {"occupancy_category": "I", "non_cyclone_or_cyclone_38_44": 0.87, "cyclone_v_gt_44": 0.77},
 {"occupancy_category": "II", "non_cyclone_or_cyclone_38_44": 1.00, "cyclone_v_gt_44": 1.00},
 {"occupancy_category": "III", "non_cyclone_or_cyclone_38_44": 1.15, "cyclone_v_gt_44": 1.15},
 {"occupancy_category": "IV", "non_cyclone_or_cyclone_38_44": 1.15, "cyclone_v_gt_44": 1.15}])

# ---- live loads (Table 6.2.3)
LL = []
def L(group, use, u=None, c=None, notes="", see=""):
    LL.append({"group": group, "use": use, "uniform_kn_m2": u, "concentrated_kn": c, "notes": list(notes), "see": see})
G="Access floor systems"; L(G,"Office use",2.40,9.0); L(G,"Computer use",4.80,9.0)
L("Armories and drill rooms","Armories and drill rooms",7.20)
G="Assembly areas and theaters"
L(G,"Fixed seats (fastened to floor)",2.90); L(G,"Lobbies",4.80); L(G,"Movable seats",4.80); L(G,"Platforms (assembly)",4.80); L(G,"Stage floors",7.20)
G="Balconies (exterior)"; L(G,"Balconies (exterior)",4.80); L(G,"On one- and two-family residences only, not exceeding 19.3 m2",2.90)
L("Bowling alleys, poolrooms and similar recreational areas","Bowling alleys, poolrooms and similar recreational areas",3.60)
L("Catwalks","Catwalks for maintenance access",2.00,1.33)
G="Corridors"; L(G,"First floor",4.80); L(G,"Other floors",see="Same as the occupancy served, except as indicated elsewhere in the table")
L("Dance halls and ballrooms","Dance halls and ballrooms",4.80)
L("Decks","Decks (patio and roof)",see="Same as the area served, or for the type of occupancy accommodated")
L("Dining rooms and restaurants","Dining rooms and restaurants",4.80)
L("Elevator machine room","Elevator machine room grating (on an area of 2,580 mm2)",c=1.33)
L("Light floor plate","Finish light floor plate construction (on an area of 645 mm2)",c=0.90)
G="Fire escapes"; L(G,"Fire escapes",4.80); L(G,"On single-family dwellings only",2.00)
L("Fixed ladders","Fixed ladders",see="See Sec 2.3.11")
L("Garages","Garages (passenger vehicles only), trucks and buses",2.0,notes="bc")
L("Grandstands","Grandstands",see="See Stadiums and arenas, Bleachers")
L("Gymnasiums","Gymnasiums: main floors and balconies",4.80)
L("Handrails","Handrails, guardrails and grab bars",see="See Sec 2.3.11")
G="Hospitals"; L(G,"Operating rooms, laboratories",2.90,4.50); L(G,"Patient rooms",2.00,4.50); L(G,"Corridors above first floor",3.80,4.50)
L("Hotels","Hotels",see="See Residential")
G="Libraries"; L(G,"Reading rooms",2.90,4.50); L(G,"Stack rooms",7.20,4.50,"d"); L(G,"Corridors above first floor",3.80,4.50)
G="Manufacturing"
L(G,"Light",4.00,6.00,"*"); L(G,"Medium",6.00,9.00,"*"); L(G,"Heavy",12.00,13.40,"*")
L(G,"Garments manufacturing floor except stacking or storage area",4.00,None,"e")
L(G,"Stacking or storage area of garments manufacturing industry",6.00,10.00,"f")
L("Marquees","Marquees",3.60)
G="Office buildings"
L(G,"Lobbies and first-floor corridors",4.80,9.00); L(G,"Offices",2.40,9.00); L(G,"Corridors above first floor",3.80,9.00)
L(G,"File and computer rooms",see="Design for heavier loads based on anticipated occupancy")
G="Penal institutions"; L(G,"Cell blocks",2.00); L(G,"Corridors",4.80)
G="Residential: dwellings (one- and two-family)"
L(G,"Uninhabitable attics without storage",0.50); L(G,"Uninhabitable attics with storage",1.00)
L(G,"Habitable attics and sleeping areas",1.50); L(G,"All other areas except stairs and balconies",2.00)
G="Residential: hotels and multifamily houses"
L(G,"Private rooms and corridors serving them",2.00); L(G,"Public rooms and corridors serving them",4.80)
L("Reviewing stands","Reviewing stands, grandstands and bleachers",4.80,None,"g")
G="Roofs"
L(G,"Ordinary flat roof",1.00,None,"h"); L(G,"Pitched and curved roofs",see="See Table 6.2.4")
L(G,"Roofs used for promenade purposes",2.90); L(G,"Roofs used for roof gardens or assembly purposes",4.80)
L(G,"Roofs used for other special purposes",notes="i",see="See note i")
L(G,"Awnings and canopies: fabric on a lightweight rigid skeleton (nonreducible)",0.24)
L(G,"Awnings and canopies: all other construction",1.00)
L(G,"Primary roof members exposed to a work floor: single panel point of lower chord of roof trusses, or any point along primary members supporting roofs over manufacturing, storage warehouses and repair garages",None,9.00)
L(G,"Primary roof members exposed to a work floor: all other occupancies",None,1.33)
L(G,"All roof surfaces subject to maintenance workers",None,1.33)
G="Schools"; L(G,"Classrooms",2.00,4.50); L(G,"Corridors above first floor",3.80,4.50); L(G,"First-floor corridors",4.80,4.50)
L("Scuttles","Scuttles, skylight ribs and accessible ceilings",None,0.90)
L("Sidewalks","Sidewalks, vehicular driveways and yards subject to trucking",12.00,35.60,"jk")
G="Stadiums and arenas"; L(G,"Bleachers",4.80,None,"g"); L(G,"Fixed seats (fastened to floor)",2.90,None,"g")
G="Stairs and exit ways"; L(G,"Stairs and exit ways",4.80,None,"l",see="Concentrated load: see note"); L(G,"One- and two-family residences only",2.00)
L("Storage above ceilings","Storage areas above ceilings",1.00)
G="Storage warehouses"; L(G,"Light",6.00); L(G,"Heavy",12.00)
G="Stores"; L(G,"Retail, first floor",4.80,4.50); L(G,"Retail, upper floors",3.60,4.50); L(G,"Wholesale, all floors",6.00,4.50)
L("Vehicle barriers","Vehicle barriers",see="See Sec 2.3.11")
L("Walkways","Walkways and elevated platforms (other than exit ways)",2.90)
L("Yards and terraces","Yards and terraces, pedestrian",4.80)
for i, r in enumerate(LL): r["id"] = i
NOTES = {
 "a": "Table loads assume the average weight of equipment, machinery, raw materials and products on the floor is below the tabulated value. If it is higher, use the actual maximum probable weight.",
 "b": "Garage floors: use the table uniform load or a concentrated load. Passenger-vehicle garages (up to nine passengers): 13.35 kN on a 114 mm x 114 mm jack footprint. Mechanical parking without slab or deck, passenger cars only: 10 kN per wheel.",
 "c": "Garages for trucks and buses: design by an approved method with truck and bus loadings.",
 "d": "Applies to non-mobile double-faced library stacks with unit height up to 2290 mm, shelf depth up to 300 mm per face, and aisles of at least 900 mm.",
 "e": "Subject to live load reduction per Sec 2.3.13.",
 "f": "Applies to a maximum floor height of 3.5 m. For greater floor height increase the loads proportionally.",
 "g": "Add horizontal swaying forces per row of seats: 0.350 kN per metre parallel to the rows and 0.15 kN per metre perpendicular to the rows (need not act together).",
 "h": "Where reduced below 1.0 kN/m2 under Sec 2.3.14.1 for continuous members, apply the reduced load to adjacent or alternate spans, whichever is worse.",
 "i": "Roofs for other special purposes: design for appropriate loads approved by the authority having jurisdiction.",
 "j": "Other uniform loads from an approved truck-loading method must also be considered where appropriate.",
 "k": "The concentrated wheel load acts on a 114 mm x 114 mm jack footprint.",
 "l": "Minimum concentrated load on stair treads (on an area of 2,580 mm2) is 1.33 kN.",
 "*": "Industrial loadings vary. Light, medium and heavy are minimums; check actual loads and design for them if they are higher."}
m = meta("6.2.3", "Minimum uniformly distributed and concentrated live loads (notes paraphrased)", "3114-3119", "extracted from the PDF text layer; pages 3117 checked against the page image")
m["notes"] = NOTES
m["general_note"] = "Concentrated loads act on 300 mm x 300 mm unless stated. Sec 2.3.13 allows live load reduction."
dump("floor_live_loads", m, LL)

dump("roof_live_loads", meta("6.2.4", "Minimum roof live loads", 3120, "extracted from the PDF text layer"), [
 {"type": "I", "roof": "Flat roof (slope = 0)", "distributed_kn_m2": None, "concentrated_kn": None, "see": "See Table 6.2.3"},
 {"type": "II", "roof": "Pitched or sloped roof (0 < slope < 1/3); arched roof or dome (rise < 1/8 span)", "distributed_kn_m2": 1.0, "concentrated_kn": 0.9},
 {"type": "III", "roof": "Pitched or sloped roof (1/3 <= slope < 1.0); arched roof or dome (1/8 <= rise < 3/8 span)", "distributed_kn_m2": 0.8, "concentrated_kn": 0.9},
 {"type": "IV", "roof": "Pitched or sloped roof (slope >= 1.0); arched roof or dome (rise >= 3/8 span)", "distributed_kn_m2": 0.6, "concentrated_kn": 0.9},
 {"type": "V", "roof": "Greenhouse and agriculture buildings", "distributed_kn_m2": 0.5, "concentrated_kn": 0.9},
 {"type": "VI", "roof": "Canopies and awnings, except those with cloth covers", "distributed_kn_m2": None, "concentrated_kn": None, "see": "Same as I to IV based on type and slope"}])

dump("load_combinations", meta("Sec 2.7.2.1 and 2.7.3.1", "Load combinations: allowable stress and strength design", "3265-3266", IMG, "Bangladesh National Building Code (BNBC) 2020, Part 6, Chapter 2, Sec 2.7"), [
 {"method": "strength", "n": 1, "expr": "1.4(D + F)"},
 {"method": "strength", "n": 2, "expr": "1.2(D + F + T) + 1.6(L + H) + 0.5(Lr or R)"},
 {"method": "strength", "n": 3, "expr": "1.2D + 1.6(Lr or R) + (L or 0.8W)"},
 {"method": "strength", "n": 4, "expr": "1.2D + 1.6W + L + 0.5(Lr or R)"},
 {"method": "strength", "n": 5, "expr": "1.2D + 1.0E + 1.0L"},
 {"method": "strength", "n": 6, "expr": "0.9D + 1.6W + 1.6H"},
 {"method": "strength", "n": 7, "expr": "0.9D + 1.0E + 1.6H"},
 {"method": "allowable", "n": 1, "expr": "D + F"},
 {"method": "allowable", "n": 2, "expr": "D + H + F + L + T"},
 {"method": "allowable", "n": 3, "expr": "D + H + F + (Lr or R)"},
 {"method": "allowable", "n": 4, "expr": "D + H + F + 0.75(L + T) + (Lr or R)"},
 {"method": "allowable", "n": 5, "expr": "D + H + F + (W or 0.7E)"},
 {"method": "allowable", "n": 6, "expr": "D + H + F + 0.75(W or 0.7E) + 0.75L + 0.75(Lr or R)"},
 {"method": "allowable", "n": 7, "expr": "0.6D + W + H"},
 {"method": "allowable", "n": 8, "expr": "0.6D + 0.7E + H"}])
