#!/usr/bin/env python3
"""Generate the printable Fall-Protection toolbox-talk one-pager for the OSHA module.
Real OSHA data (Commonly Used Statistics, retrieved 2026-06-15). Uses fpdf2 from the
resume venv. Run:
  /mnt/c/Users/PanchoSanza/projects/resume/.venv/bin/python make_osha_toolbox.py
"""
from fpdf import FPDF

NAVY=(28,51,98); ACCENT=(45,90,140); GRAY=(110,110,110); DARK=(33,33,33)
ORANGE=(196,93,28); LIGHT=(238,242,248)
OUT="/mnt/c/Users/PanchoSanza/projects/GitHub/open-ed-lab/industry/osha-safety-training/toolbox-talk-fall-protection.pdf"


class Doc(FPDF):
    def footer(self):
        self.set_y(-11); self.set_font("Helvetica","I",7.5); self.set_text_color(*GRAY)
        self.cell(0,5,"Open Ed Lab - sample safety-training artifact. Real OSHA data (osha.gov/data/commonstats, 2026-06-15). Verify current standards for your site.",align="C")
    def sec(self,t,color=ACCENT):
        self.ln(1.5); self.set_font("Helvetica","B",11.5); self.set_text_color(*color)
        self.cell(0,6,t,new_x="LMARGIN",new_y="NEXT"); self.set_text_color(*DARK)
    def li(self,t):
        x=self.l_margin; y=self.get_y()
        self.set_fill_color(*ACCENT); self.ellipse(x+0.8,y+1.9,1.3,1.3,style="F")
        self.set_x(x+5); self.set_font("Helvetica","",10.2)
        self.multi_cell(self.epw-5,5,t,new_x="LMARGIN",new_y="NEXT"); self.ln(0.5)


p=Doc(format="Letter",unit="mm"); p.set_auto_page_break(True,margin=14); p.set_margins(16,14,16); p.add_page()
# Orange safety banner
p.set_fill_color(*ORANGE); p.rect(0,0,p.w,24,style="F")
p.set_xy(p.l_margin,5); p.set_text_color(255,255,255); p.set_font("Helvetica","B",16)
p.cell(0,8,"TOOLBOX TALK: Fall Protection",new_x="LMARGIN",new_y="NEXT")
p.set_x(p.l_margin); p.set_font("Helvetica","I",9.5); p.set_text_color(255,235,220)
p.cell(0,5,"OSHA's #1 most-cited standard  -  29 CFR 1926.501")
p.set_y(30); p.set_text_color(*DARK)

p.set_font("Helvetica","",10)
p.cell(0,6,"Date: ______________   Site/Crew: __________________   Led by: __________________",
       new_x="LMARGIN",new_y="NEXT"); p.ln(1)

p.sec("Why this matters")
p.set_font("Helvetica","",10.2)
p.multi_cell(0,5,"In 2023 there were 5,283 fatal work injuries in the U.S. - about 15 worker "
                 "deaths every day. Fall Protection is OSHA's #1 most-frequently-cited standard "
                 "(FY2024), and falls are a leading cause of those deaths. Most are preventable.")

p.sec("Key rules", ORANGE)
for t in ["Use guardrails or a personal fall-arrest system above the trigger height for the job.",
          "Inspect harnesses, lanyards, and anchor points BEFORE each use - tag out anything damaged.",
          "Cover or guard every floor hole and open edge.",
          "Keep ladders and scaffolds on stable ground; 3 points of contact on ladders."]:
    p.li(t)

p.sec("Spot the hazard (discuss as a crew)")
for t in ["Find THREE fall hazards in today's work area and name the control for each.",
          "What is the trigger height for fall protection on this task?"]:
    p.li(t)

p.ln(1); p.set_fill_color(*LIGHT); p.set_draw_color(*ORANGE)
y=p.get_y(); p.rect(p.l_margin,y,p.epw,14,style="DF"); p.set_xy(p.l_margin+3,y+2.2)
p.set_font("Helvetica","B",10); p.set_text_color(*NAVY)
p.multi_cell(p.epw-6,5,"STOP-WORK TRIGGER: if anyone could fall and the control is missing or "
                       "broken, STOP, tag out the area, and tell your supervisor now.")
p.set_text_color(*DARK)

p.ln(2); p.sec("Attendance (sign in)")
p.set_font("Helvetica","",10); p.set_draw_color(190,195,202); p.set_line_width(0.2)
for _ in range(5):
    yy=p.get_y()+6; p.line(p.l_margin,yy,p.w-p.r_margin,yy); p.ln(8)

p.output(OUT); print("wrote", OUT)
