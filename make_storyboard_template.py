#!/usr/bin/env python3
"""Generate the printable 8-frame Door-Scene storyboard template (with arrow legend).
Uses fpdf2 from the resume venv. Run:
  /mnt/c/Users/PanchoSanza/projects/resume/.venv/bin/python make_storyboard_template.py
"""
from fpdf import FPDF

NAVY=(28,51,98); ACCENT=(45,90,140); GRAY=(110,110,110); DARK=(33,33,33); LIGHT=(238,242,248)
OUT="/mnt/c/Users/PanchoSanza/projects/GitHub/open-ed-lab/creative/door-scene-film/storyboard-template.pdf"

p=FPDF(format="Letter",unit="mm")
p.set_auto_page_break(False)
p.set_margins(14,12,14)
p.add_page()
W=p.w

# Title banner
p.set_fill_color(*NAVY); p.rect(0,0,W,16,style="F")
p.set_xy(14,3.5); p.set_text_color(255,255,255); p.set_font("Helvetica","B",15)
p.cell(0,8,"Door Scene - Storyboard",new_x="LMARGIN",new_y="NEXT")
p.set_xy(14,10.5); p.set_font("Helvetica","I",8.5); p.set_text_color(210,220,235)
p.cell(0,4,"Name / Group: ______________________________     8-10 frames")

# Name line area / legend box
p.set_text_color(*DARK)
ly=19
p.set_fill_color(*LIGHT); p.set_draw_color(*ACCENT); p.set_line_width(0.3)
p.rect(14, ly, W-28, 17, style="DF")
p.set_xy(16, ly+1.5); p.set_font("Helvetica","B",9); p.set_text_color(*NAVY)
p.cell(0,4,"Movement legend (draw arrows on your frames):",new_x="LMARGIN",new_y="NEXT")
p.set_font("Helvetica","",8.4); p.set_text_color(*DARK)
legend=[
 "->  inside the frame  =  ACTOR / subject moves that way",
 "->  crossing the frame edge  =  entrance (in) or exit (out)",
 "->  on / outside the border (labeled)  =  CAMERA move",
 "Label camera moves:  PAN  /  TILT  /  DOLLY  /  ZOOM",
]
colx=[16, 16+(W-28)/2]
for i,t in enumerate(legend):
    p.set_xy(colx[i%2], ly+6.0 + (i//2)*4.6)
    p.cell((W-28)/2-2,4,t)

# Frames: 2 columns x 4 rows
fw=82; fh=46; gap=8
total=fw*2+gap
lx=(W-total)/2; rx=lx+fw+gap
y0=41; pitch=fh+8
p.set_draw_color(120,120,120); p.set_line_width(0.4)
for i in range(8):
    col=i%2; row=i//2
    x=lx if col==0 else rx
    y=y0+row*pitch
    p.rect(x,y,fw,fh)  # the 16:9-ish shot frame
    # caption line under the frame
    p.set_xy(x, y+fh+1.2); p.set_font("Helvetica","B",8.2); p.set_text_color(*ACCENT)
    p.cell(16,4,f"Shot {i+1}")
    p.set_font("Helvetica","",7.8); p.set_text_color(*GRAY)
    p.cell(fw-16,4,"Move/notes: ______________________",align="R")

p.output(OUT); print("wrote", OUT)
