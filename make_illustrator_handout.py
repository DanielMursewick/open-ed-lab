#!/usr/bin/env python3
"""Generate the printable student quick-reference for the Illustrator vector-portrait
lesson. Uses fpdf2 from the resume venv. Run:
  /mnt/c/Users/PanchoSanza/projects/resume/.venv/bin/python make_illustrator_handout.py
"""
from fpdf import FPDF

NAVY=(28,51,98); ACCENT=(45,90,140); GRAY=(110,110,110); DARK=(33,33,33); LIGHT=(238,242,248)
ORANGE=(196,93,28)
OUT="/mnt/c/Users/PanchoSanza/projects/GitHub/open-ed-lab/creative/illustrator-vector-portrait/student-quick-reference.pdf"


class Doc(FPDF):
    def footer(self):
        self.set_y(-11); self.set_font("Helvetica","I",7.5); self.set_text_color(*GRAY)
        self.cell(0,5,"Open Ed Lab - Vector Portraits in Adobe Illustrator - student quick reference",align="C")
    def tool(self, name, shortcut, lines):
        self.ln(1); self.set_font("Helvetica","B",11.5); self.set_text_color(*ACCENT)
        tag = f"  ({shortcut})" if shortcut else ""
        self.cell(0,6,name+tag,new_x="LMARGIN",new_y="NEXT"); self.set_text_color(*DARK)
        for t in lines:
            x=self.l_margin; y=self.get_y()
            self.set_fill_color(*ACCENT); self.ellipse(x+0.8,y+1.9,1.3,1.3,style="F")
            self.set_x(x+5); self.set_font("Helvetica","",10)
            self.multi_cell(self.epw-5,4.9,t,new_x="LMARGIN",new_y="NEXT"); self.ln(0.3)


p=Doc(format="Letter",unit="mm"); p.set_auto_page_break(True,margin=14); p.set_margins(16,14,16); p.add_page()
p.set_fill_color(*NAVY); p.rect(0,0,p.w,22,style="F")
p.set_xy(p.l_margin,5); p.set_text_color(255,255,255); p.set_font("Helvetica","B",15)
p.cell(0,8,"Vector Portraits in Adobe Illustrator",new_x="LMARGIN",new_y="NEXT")
p.set_x(p.l_margin); p.set_font("Helvetica","I",9.5); p.set_text_color(205,216,232)
p.cell(0,5,"Student Quick Reference  -  Layers | Pen | Eyedropper")
p.set_y(27); p.set_text_color(*DARK)

p.set_font("Helvetica","B",12); p.set_text_color(*NAVY)
p.cell(0,6,"Your 3 tools",new_x="LMARGIN",new_y="NEXT"); p.set_text_color(*DARK)
p.tool("Layers panel", "Window > Layers", [
    "Layers are clear sheets stacked up - higher = in front.",
    "Eye icon = show/hide. Padlock column = LOCK (can't move or edit).",
    "Create New Layer button (bottom) adds a layer to draw on."])
p.tool("Pen tool", "P", [
    "Click to drop anchor points; Illustrator connects them.",
    "Click = straight corners (what we want). Close a shape by clicking the first point.",
    "Each closed shape can be filled. Set stroke = NONE, fill = ON."])
p.tool("Eyedropper tool", "I", [
    "Samples color from anything - including your photo.",
    "Select your shape, switch to Eyedropper, click the photo underneath -> it fills with that color."])

p.ln(1); p.set_font("Helvetica","B",12); p.set_text_color(*ORANGE)
p.cell(0,6,"The 8 steps",new_x="LMARGIN",new_y="NEXT"); p.set_text_color(*DARK)
steps=[
 "Find a HIGH-RES photo of a person or animal.",
 "File > Place the photo (it lands on Layer 1).",
 "LOCK Layer 1 so the photo can't move.",
 "Create a new Layer 2 on top; select it.",
 "Pen tool: draw a small closed shape over part of the photo (stroke = none).",
 "Select the shape, then Eyedropper-click the photo to fill it with that color.",
 "Repeat - hundreds of times - small shapes in detailed areas, larger in flat areas.",
 "Hide or unlock Layer 1 to reveal your vector portrait."]
p.set_font("Helvetica","",10)
for i,s in enumerate(steps,1):
    x=p.l_margin; y=p.get_y()
    p.set_fill_color(*ORANGE); p.set_text_color(255,255,255)
    p.ellipse(x,y,5.2,5.2,style="F")
    p.set_xy(x,y+0.5); p.set_font("Helvetica","B",9); p.cell(5.2,4.2,str(i),align="C")
    p.set_xy(x+7,y); p.set_text_color(*DARK); p.set_font("Helvetica","",10)
    p.multi_cell(p.epw-7,5,s,new_x="LMARGIN",new_y="NEXT"); p.ln(1)

p.ln(1); p.set_fill_color(*LIGHT); p.set_draw_color(*ACCENT)
y=p.get_y(); p.rect(p.l_margin,y,p.epw,14,style="DF"); p.set_xy(p.l_margin+3,y+2.2)
p.set_font("Helvetica","B",10); p.set_text_color(*NAVY)
p.multi_cell(p.epw-6,5,"Pro tips: LOCK the photo first (so you don't drag it). Tap P and I to "
                       "switch tools fast. No outline? Set stroke to none. Save often!")

p.output(OUT); print("wrote", OUT)
