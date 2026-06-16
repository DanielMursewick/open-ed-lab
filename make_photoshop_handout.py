#!/usr/bin/env python3
"""Printable student quick-reference for the Photoshop compositing lesson.
Uses fpdf2 from the resume venv. Run:
  /mnt/c/Users/PanchoSanza/projects/resume/.venv/bin/python make_photoshop_handout.py
"""
from fpdf import FPDF

NAVY=(28,51,98); ACCENT=(45,90,140); GRAY=(110,110,110); DARK=(33,33,33); LIGHT=(238,242,248)
TEAL=(20,110,120)
OUT="/mnt/c/Users/PanchoSanza/projects/GitHub/open-ed-lab/creative/photoshop-compositing/student-quick-reference.pdf"


class Doc(FPDF):
    def footer(self):
        self.set_y(-11); self.set_font("Helvetica","I",7.5); self.set_text_color(*GRAY)
        self.cell(0,5,"Open Ed Lab - Photoshop Compositing - student quick reference",align="C")
    def head(self,t,color=NAVY):
        self.ln(1.2); self.set_font("Helvetica","B",12); self.set_text_color(*color)
        self.cell(0,6,t,new_x="LMARGIN",new_y="NEXT"); self.set_text_color(*DARK)
    def bullet(self,t,bold_lead=None):
        x=self.l_margin; y=self.get_y()
        self.set_fill_color(*ACCENT); self.ellipse(x+0.8,y+1.8,1.3,1.3,style="F")
        self.set_x(x+5)
        if bold_lead:
            self.set_font("Helvetica","B",9.6); self.write(4.7, bold_lead+" ")
            self.set_font("Helvetica","",9.6); self.write(4.7, t); self.ln(4.9)
        else:
            self.set_font("Helvetica","",9.6)
            self.multi_cell(self.epw-5,4.7,t,new_x="LMARGIN",new_y="NEXT")
        self.ln(0.3)


p=Doc(format="Letter",unit="mm"); p.set_auto_page_break(False); p.set_margins(15,12,15); p.add_page()
p.set_fill_color(*NAVY); p.rect(0,0,p.w,20,style="F")
p.set_xy(15,4.5); p.set_text_color(255,255,255); p.set_font("Helvetica","B",15)
p.cell(0,8,"Photoshop Compositing",new_x="LMARGIN",new_y="NEXT")
p.set_x(15); p.set_font("Helvetica","I",9); p.set_text_color(205,216,232)
p.cell(0,5,"Student Quick Reference  -  Selections | Layers | Transform | Adjustments")
p.set_y(24); p.set_text_color(*DARK)

p.head("Core moves")
p.bullet("trace a shape; what you copy/paste lands on a NEW layer.", "Lasso (L):")
p.bullet("higher layer = in front. Drag layers to reorder = fake depth.", "Layer order:")
p.bullet("Ctrl+T to resize/rotate; hold Shift to keep proportions; Enter to apply.", "Free Transform:")
p.bullet("Brightness/Contrast, Hue/Saturation, Color Balance, Curves - match color & light.", "Image > Adjustments:")
p.bullet("Ctrl+C copy, Ctrl+V paste, Ctrl+T transform. Name your layers!", "Shortcuts:")

p.head('Project 1 - "In the Hand"', TEAL)
for i,t in enumerate([
   "Open the hand photo (bottom layer).",
   "Lasso the fingers that would wrap an object; copy + paste = new fingers layer.",
   "Put the object (apple/pencil/ball) on a layer BETWEEN hand and fingers.",
   "Fingers on top -> object looks held. Ctrl+T to scale the object."],1):
    p.bullet(t, f"{i}.")

p.head('Project 2 - "Recast"', TEAL)
for i,t in enumerate([
   "Bring the new face in on its OWN layer on top.",
   "Ctrl+T to resize/angle it to fit the poster.",
   "Image > Adjustments to match color grading & lighting.",
   "Copy hair/hats/sunglasses from the original onto a NEW top layer so it blends.",
   "Clean up the edges so the face sits naturally."],1):
    p.bullet(t, f"{i}.")

p.ln(1); p.set_fill_color(*LIGHT); p.set_draw_color(*ACCENT)
y=p.get_y(); p.rect(p.l_margin,y,p.epw,15,style="DF"); p.set_xy(p.l_margin+3,y+2.2)
p.set_font("Helvetica","B",9.6); p.set_text_color(*NAVY)
p.multi_cell(p.epw-6,4.7,"Edit responsibly: only edit images of real people WITH permission; never post "
                         "edits meant to deceive. If you can do this, anyone can - so question the images you see.")

p.output(OUT); print("wrote", OUT)
