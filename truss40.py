"""pip install anastruct ; python truss40.py [truss40.json]"""
import sys
import json
from pathlib import Path
from anastruct import SystemElements

path = Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_suffix(".json")
data = json.loads(path.read_text(encoding="utf-8-sig"))
pts = data["points"]
ss = SystemElements()
ids = []
for i,j,kind,area in data["bars"]:
    ids.append(ss.add_truss_element(location=[pts[i],pts[j]], EA=data["E_kN_m2"]*area*1e-4))
nodes = [ss.find_node_id(p) for p in pts]
ss.add_support_hinged(node_id=nodes[0])
ss.add_support_roll(node_id=nodes[8],direction="x")
loads = data["loads"]
for i in range(9):
    f = loads["q"]*(2.5 if i in (0,8) else 5)
    f += {2:loads["P"],6:loads["R"]}.get(i,0)
    if f:
        ss.point_load(node_id=nodes[9+i],Fy=-f)
ss.solve()
for n,e in enumerate(ids,1):
    print(n,ss.get_element_results(element_id=e)["Nmax"],"kN")
ss.show_structure()
ss.show_reaction_force()
ss.show_axial_force()
ss.show_displacement()
