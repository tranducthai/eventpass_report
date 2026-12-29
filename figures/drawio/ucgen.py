"""Vẽ biểu đồ use case phân rã với đường nối thẳng.
Đọc tệp .puml (actor, rectangle, usecase, liên kết), xuất SVG (→ PNG) và .drawio.
Cách dùng: python3 ucgen.py 2-3.puml out_basename
"""
import math, re, sys
from xml.sax.saxutils import escape

src = open(sys.argv[1], encoding="utf-8").read()
out = sys.argv[2]

actor = re.search(r'actor "([^"]+)" as (\w+)', src)
A_LABEL, A_ID = actor.group(1), actor.group(2)
TITLE = re.search(r'rectangle "([^"]+)"', src).group(1)
ucs = {m.group(2): m.group(1).replace("\\n", "\n") for m in re.finditer(r'usecase "([^"]+)" as (\w+)', src)}
mains = [m.group(1) for m in re.finditer(rf'^{A_ID} -- (\w+)', src, re.M)]
rels = []  # (parent, child, kind, arrow_to_parent)
for m in re.finditer(r'^(\w+) (<\.\.|\.\.>) (\w+) : <<(\w+)>>', src, re.M):
    a, arr, b, kind = m.groups()
    # include: base ..> included ; extend: base <.. ext
    parent, child = a, b
    to_parent = arr == "<.."
    rels.append((parent, child, kind, to_parent))
children = {u: [r for r in rels if r[0] == u] for u in mains}

FS = 17
def text_w(s): return max(len(t) for t in s.split("\n")) * FS * 0.56
def uc_size(lbl):
    lines = lbl.count("\n") + 1
    return max(190, text_w(lbl) + 70), 34 + lines * FS * 1.25

ROW = 92
COL_A, COL_B = 470, 960          # tâm x của cột use case chính / mở rộng
AX = 95                          # tâm x tác nhân
pos = {}
y = 100
for u in mains:
    kids = children[u]
    n = max(1, len(kids))
    block = n * ROW
    pos[u] = (COL_A, y + block / 2)
    for i, (_, c, _, _) in enumerate(kids):
        pos[c] = (COL_B, y + ROW / 2 + i * ROW)
    y += block
size = {u: uc_size(ucs[u]) for u in pos}
# Xếp các use case chính theo hình chữ V quanh tác nhân để đường nối thẳng không cắt use case khác
mid = (pos[mains[0]][1] + pos[mains[-1]][1]) / 2
AY = mid - 30                     # đỉnh hình người, thân ở ngang giữa
ANC = (AX + 28, AY + 30)
def hits(seg_end, u, pad=10):
    cx, cy = pos[u]; a = size[u][0] / 2 + pad; b = size[u][1] / 2 + pad
    for k in range(1, 200):
        t = k / 200
        x = ANC[0] + (seg_end[0] - ANC[0]) * t; yy = ANC[1] + (seg_end[1] - ANC[1]) * t
        if ((x - cx) / a) ** 2 + ((yy - cy) / b) ** 2 < 1: return True
    return False
placed = []
for u in sorted(mains, key=lambda u: abs(pos[u][1] - ANC[1])):
    left = AX + 260
    while True:
        end = (left, pos[u][1])
        if not any(hits(end, o) for o in placed): break
        left += 8
    pos[u] = (left + size[u][0] / 2, pos[u][1])
    placed.append(u)
right_a = max(pos[u][0] + size[u][0] / 2 for u in mains)
has_b = any(children.values())
if has_b:
    kids_w = max(size[c][0] for u in mains for (_, c, _, _) in children[u])
    COL_B = max(COL_B, right_a + 200 + kids_w / 2)
    for u in mains:
        for (_, c, _, _) in children[u]:
            pos[c] = (COL_B, pos[c][1])
    W = COL_B + kids_w / 2 + 40
else:
    W = right_a + 40
H = y + 30
SYS = (AX + 120, 15, W - AX - 135, H - 30)

def ell_edge(u, tx, ty):
    """Điểm trên viền elip u theo hướng tới (tx, ty)."""
    cx, cy = pos[u]; w, h = size[u]; a, b = w / 2, h / 2
    dx, dy = tx - cx, ty - cy
    if dx == dy == 0: return cx, cy
    t = 1 / math.sqrt((dx / a) ** 2 + (dy / b) ** 2)
    return cx + dx * t, cy + dy * t

F = "font-family='Liberation Sans, Arial, sans-serif'"
s = [f"<svg xmlns='http://www.w3.org/2000/svg' width='{W}' height='{H}' viewBox='0 0 {W} {H}'>",
     f"<rect width='{W}' height='{H}' fill='white'/>",
     f"<rect x='{SYS[0]}' y='{SYS[1]}' width='{SYS[2]}' height='{SYS[3]}' rx='10' fill='none' stroke='black' stroke-width='1.5'/>",
     f"<text x='{SYS[0]+SYS[2]/2}' y='{SYS[1]+40}' text-anchor='middle' font-size='26' font-weight='bold' {F}>{escape(TITLE)}</text>"]
def text(x, y, label, size=FS, extra=""):
    parts = label.split("\n"); y0 = y - (len(parts) - 1) * size * 0.62 + size * 0.36
    for i, t in enumerate(parts):
        s.append(f"<text x='{x:.1f}' y='{y0 + i*size*1.25:.1f}' text-anchor='middle' font-size='{size}' {F} {extra}>{escape(t)}</text>")

# tác nhân → use case chính
ax_anchor = (AX + 28, AY + 30)
for u in mains:
    p = (pos[u][0] - size[u][0] / 2, pos[u][1])
    s.append(f"<line x1='{ax_anchor[0]}' y1='{ax_anchor[1]}' x2='{p[0]:.1f}' y2='{p[1]:.1f}' stroke='black' stroke-width='1.3'/>")
# include / extend
s.append("<defs><marker id='ar' viewBox='0 0 12 12' refX='11' refY='6' markerWidth='12' markerHeight='12' orient='auto' markerUnits='userSpaceOnUse'>"
         "<path d='M1,1 L11,6 L1,11' fill='none' stroke='black' stroke-width='1.3'/></marker></defs>")
for parent, child, kind, to_parent in rels:
    a, b = (child, parent) if to_parent else (parent, child)
    p = ell_edge(a, *pos[b]); q = ell_edge(b, *pos[a])
    s.append(f"<line x1='{p[0]:.1f}' y1='{p[1]:.1f}' x2='{q[0]:.1f}' y2='{q[1]:.1f}' stroke='black' stroke-width='1.2' stroke-dasharray='7,5' marker-end='url(#ar)'/>")
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    s.append(f"<rect x='{mx-45}' y='{my-24}' width='90' height='20' fill='white'/>")
    text(mx, my - 14, f"«{kind}»", 16)
for u, (x, yy) in pos.items():
    w, h = size[u]
    s.append(f"<ellipse cx='{x}' cy='{yy}' rx='{w/2:.1f}' ry='{h/2:.1f}' fill='white' stroke='black' stroke-width='1.3'/>")
    text(x, yy, ucs[u])
x, y0, r = AX, AY, 10
s += [f"<circle cx='{x}' cy='{y0+r}' r='{r}' fill='white' stroke='black' stroke-width='1.4'/>",
      f"<line x1='{x}' y1='{y0+2*r}' x2='{x}' y2='{y0+44}' stroke='black' stroke-width='1.4'/>",
      f"<line x1='{x-17}' y1='{y0+30}' x2='{x+17}' y2='{y0+30}' stroke='black' stroke-width='1.4'/>",
      f"<line x1='{x}' y1='{y0+44}' x2='{x-14}' y2='{y0+66}' stroke='black' stroke-width='1.4'/>",
      f"<line x1='{x}' y1='{y0+44}' x2='{x+14}' y2='{y0+66}' stroke='black' stroke-width='1.4'/>"]
text(x, y0 + 88, A_LABEL, 18)
s.append("</svg>")
open(out + ".svg", "w", encoding="utf-8").write("\n".join(s))

# draw.io (đường thẳng: edgeStyle none)
cells = ["<mxCell id='0'/>", "<mxCell id='1' parent='0'/>"]
def v(id_, value, style, x, y, w, h):
    cells.append(f"<mxCell id='{id_}' value='{escape(value).replace(chr(10), '&#xa;')}' style='{style}' vertex='1' parent='1'>"
                 f"<mxGeometry x='{x:.0f}' y='{y:.0f}' width='{w:.0f}' height='{h:.0f}' as='geometry'/></mxCell>")
v("sys", TITLE, "rounded=1;arcSize=2;whiteSpace=wrap;html=1;verticalAlign=top;fontStyle=1;fontSize=22;fillColor=none;", *SYS)
for u, (x, yy) in pos.items():
    w, h = size[u]
    v(u, ucs[u], "ellipse;whiteSpace=wrap;html=1;fontSize=15;", x - w / 2, yy - h / 2, w, h)
v(A_ID, A_LABEL, "shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;html=1;fontSize=15;", AX - 15, AY, 30, 66)
for i, u in enumerate(mains):
    cells.append(f"<mxCell id='a{i}' style='endArrow=none;html=1;' edge='1' parent='1' source='{A_ID}' target='{u}'><mxGeometry relative='1' as='geometry'/></mxCell>")
for i, (parent, child, kind, to_parent) in enumerate(rels):
    a, b = (child, parent) if to_parent else (parent, child)
    cells.append(f"<mxCell id='r{i}' value='«{kind}»' style='endArrow=open;dashed=1;html=1;fontSize=14;labelBackgroundColor=#ffffff;' edge='1' parent='1' source='{a}' target='{b}'><mxGeometry relative='1' as='geometry'/></mxCell>")
open(out + ".drawio", "w", encoding="utf-8").write(
    f"<mxfile host='app.diagrams.net'><diagram name='{escape(TITLE)}'><mxGraphModel grid='1' gridSize='10' page='0'><root>"
    + "".join(cells) + "</root></mxGraphModel></diagram></mxfile>")
