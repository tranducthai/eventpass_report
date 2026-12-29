"""Tiện ích nhỏ để viết tệp .drawio bằng Python (toạ độ tường minh)."""
from xml.sax.saxutils import escape, quoteattr

F = "fontFamily=Helvetica;"
SVC = "rounded=1;whiteSpace=wrap;html=1;arcSize=12;fillColor=#dae8fc;strokeColor=#6c8ebf;fontSize=16;" + F
GW = "rounded=1;whiteSpace=wrap;html=1;arcSize=12;fillColor=#fff2cc;strokeColor=#d6b656;fontSize=16;" + F
BOX = "rounded=1;whiteSpace=wrap;html=1;arcSize=12;fillColor=#ffffff;strokeColor=#000000;fontSize=16;" + F
RECT = "rounded=0;whiteSpace=wrap;html=1;fillColor=#f5f5f5;strokeColor=#000000;fontSize=16;" + F
DB = "shape=cylinder3;whiteSpace=wrap;html=1;boundedLbl=1;size=10;fillColor=#ffffff;strokeColor=#000000;fontSize=15;" + F
QUEUE = "shape=mxgraph.flowchart.direct_data;whiteSpace=wrap;html=1;spacingRight=14;fillColor=#ffffff;strokeColor=#000000;fontSize=15;" + F
NOTE = "shape=note;whiteSpace=wrap;html=1;size=16;align=left;spacingLeft=10;spacingRight=6;fillColor=#ffffff;strokeColor=#000000;fontSize=14;" + F
CLOUD = "ellipse;shape=cloud;whiteSpace=wrap;html=1;fillColor=#ffffff;strokeColor=#000000;fontSize=16;" + F
GROUP = "rounded=0;whiteSpace=wrap;html=1;dashed=1;dashPattern=8 6;fillColor=none;strokeColor=#000000;verticalAlign=top;align=right;spacingRight=12;spacingTop=6;fontStyle=1;fontSize=16;" + F
DGROUP = "rounded=1;arcSize=8;whiteSpace=wrap;html=1;dashed=1;dashPattern=6 4;fillColor=#ffffff;strokeColor=#000000;fontSize=15;" + F
TEXT = "text;html=1;align=center;verticalAlign=middle;whiteSpace=wrap;fontSize=14;" + F
ACTOR = "shape=umlActor;verticalLabelPosition=bottom;verticalAlign=top;html=1;outlineConnect=0;fillColor=#ffffff;fontSize=16;" + F
E = "endArrow=block;endFill=1;html=1;rounded=0;fontSize=14;labelBackgroundColor=#ffffff;strokeColor=#000000;" + F
ORTH = "edgeStyle=orthogonalEdgeStyle;"
DASH = "dashed=1;"
NOARROW = "endArrow=none;"
MONO = '<font face="Courier New">%s</font>'


class Diagram:
    def __init__(self, name, w, h):
        self.name, self.w, self.h = name, w, h
        self.cells = ["<mxCell id='0'/>", "<mxCell id='1' parent='0'/>"]
        self.n = 0

    def v(self, id_, label, style, x, y, w, h):
        self.cells.append(f"<mxCell id={quoteattr(id_)} value={quoteattr(label)} style={quoteattr(style)} vertex='1' parent='1'>"
                          f"<mxGeometry x='{x}' y='{y}' width='{w}' height='{h}' as='geometry'/></mxCell>")
        return id_

    def e(self, src, tgt, label="", style="", pts=(), exit=None, entry=None, sp=None, tp=None):
        self.n += 1
        st = E + style
        if exit: st += f"exitX={exit[0]};exitY={exit[1]};exitDx=0;exitDy=0;"
        if entry: st += f"entryX={entry[0]};entryY={entry[1]};entryDx=0;entryDy=0;"
        attrs = ""
        if src: attrs += f" source={quoteattr(src)}"
        if tgt: attrs += f" target={quoteattr(tgt)}"
        geo = "<mxGeometry relative='1' as='geometry'>"
        if sp: geo += f"<mxPoint x='{sp[0]}' y='{sp[1]}' as='sourcePoint'/>"
        if tp: geo += f"<mxPoint x='{tp[0]}' y='{tp[1]}' as='targetPoint'/>"
        if pts:
            geo += "<Array as='points'>" + "".join(f"<mxPoint x='{x}' y='{y}'/>" for x, y in pts) + "</Array>"
        geo += "</mxGeometry>"
        self.cells.append(f"<mxCell id='e{self.n}' value={quoteattr(label)} style={quoteattr(st)} edge='1' parent='1'{attrs}>{geo}</mxCell>")

    def save(self, path):
        xml = (f"<mxfile host='app.diagrams.net'><diagram name={quoteattr(self.name)}>"
               f"<mxGraphModel grid='0' page='0' pageWidth='{self.w}' pageHeight='{self.h}' background='#ffffff'><root>"
               + "".join(self.cells) + "</root></mxGraphModel></diagram></mxfile>")
        open(path, "w", encoding="utf-8").write(xml)
