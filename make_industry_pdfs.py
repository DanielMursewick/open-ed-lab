#!/usr/bin/env python3
"""Generate the downloadable artifacts for the Adverse Event Reporting module:
  - job-aid.pdf   (one-page counter quick-reference)
  - storyboard.pdf (the screen-by-screen storyboard)
Uses fpdf2 from the resume venv. All data is real (openFDA, retrieved 2026-06-15).
Run: /mnt/c/Users/PanchoSanza/projects/resume/.venv/bin/python make_industry_pdfs.py
"""
from fpdf import FPDF

NAVY=(28,51,98); ACCENT=(45,90,140); GRAY=(110,110,110); DARK=(33,33,33)
GREEN=(34,110,60); RED=(150,40,40); LIGHT=(238,242,248)
DIR="/mnt/c/Users/PanchoSanza/projects/GitHub/open-ed-lab/industry/adverse-event-reporting"


class Doc(FPDF):
    def footer(self):
        self.set_y(-11); self.set_font("Helvetica","I",7.5); self.set_text_color(*GRAY)
        self.cell(0,5,"Open Ed Lab - sample instructional-design artifact. Real openFDA data (2026-06-15). Training sample, not clinical guidance.",align="C")
    def banner(self,title,sub):
        self.set_fill_color(*NAVY); self.rect(0,0,self.w,24,style="F")
        self.set_xy(self.l_margin,6); self.set_text_color(255,255,255); self.set_font("Helvetica","B",15)
        self.cell(0,8,title,new_x="LMARGIN",new_y="NEXT")
        self.set_x(self.l_margin); self.set_font("Helvetica","I",9.5); self.set_text_color(210,220,235)
        self.cell(0,5,sub); self.set_y(30); self.set_text_color(*DARK)
    def sec(self,t):
        self.ln(1.5); self.set_font("Helvetica","B",11.5); self.set_text_color(*ACCENT)
        self.cell(0,6,t,new_x="LMARGIN",new_y="NEXT"); self.set_text_color(*DARK)
    def li(self,t,color=None):
        x=self.l_margin; y=self.get_y()
        self.set_fill_color(*(color or ACCENT)); self.ellipse(x+0.8,y+1.9,1.3,1.3,style="F")
        self.set_x(x+5); self.set_font("Helvetica","",10.2)
        if color: self.set_text_color(*color)
        self.multi_cell(self.epw-5,5,t,new_x="LMARGIN",new_y="NEXT"); self.set_text_color(*DARK); self.ln(0.6)


# ----------------------------- JOB AID -----------------------------
def job_aid():
    p=Doc(format="Letter",unit="mm"); p.set_auto_page_break(True,margin=14); p.set_margins(16,14,16); p.add_page()
    p.banner("Adverse Event Reporting - Quick Reference","Counter job aid for pharmacy technicians & staff")
    p.set_font("Helvetica","",10.2)
    p.multi_cell(0,5,"Use this when a patient reports anything unexpected about a medication. "
                     "When in doubt, document it and refer to the pharmacist.")
    p.sec("What is an adverse event?")
    p.set_font("Helvetica","",10.2)
    p.multi_cell(0,5,"Any undesirable experience associated with a medication - including a "
                     "side effect, an allergic reaction, a product-quality problem, OR the drug "
                     "simply not working.")
    p.sec("Reportable  (when in doubt, report)")
    for t in ["New or worsening side effect or allergic reaction",
              "Medication 'isn't working' / no effect  (this is real: 'Drug ineffective' is the #1 reported term across all FDA drug reports)",
              "Suspected wrong dose, wrong drug, or product/quality defect",
              "Any serious outcome (hospitalization, lasting harm)"]:
        p.li(t,GREEN)
    p.sec("Usually NOT a separate report")
    for t in ["A known, expected, mild effect already documented and resolved",
              "A general question with no actual event experienced"]:
        p.li(t,RED)
    p.sec("Your 3 steps")
    for t in ["1. DOCUMENT what the patient experienced, in their words.",
              "2. FLAG it per protocol (e.g., possible MedWatch / FAERS report).",
              "3. REFER to the pharmacist - they make the clinical call. Never advise a dose change yourself."]:
        p.li(t)
    p.ln(1); p.set_fill_color(*LIGHT); p.set_draw_color(*ACCENT)
    y=p.get_y(); p.rect(p.l_margin,y,p.epw,16,style="DF"); p.set_xy(p.l_margin+3,y+2.5)
    p.set_font("Helvetica","B",10); p.set_text_color(*NAVY)
    p.multi_cell(p.epw-6,5,"Remember: a raw count of reports does not equal risk - reports are "
                           "voluntary and unverified. Your job is accurate reporting, not diagnosis.")
    p.output(f"{DIR}/job-aid.pdf"); print("wrote job-aid.pdf")


# ----------------------------- STORYBOARD -----------------------------
SCREENS=[
 ("1. Hook","openFDA stat: #1 reported term across all drugs is 'Drug ineffective' (1,279,723). 'What counts as reportable?'","Click to continue"),
 ("2. Concept","Adverse event defined; reportable vs. not, with 3 quick examples.","Tabs reveal each"),
 ("3. Demo","The MedWatch reporting steps, numbered.","Animated walkthrough"),
 ("4. Practice","Scenario: a patient says a medication 'did nothing'.","Branching choice"),
 ("5. Feedback","Tailored feedback per choice.","Auto"),
 ("6. Knowledge check","3 scenario items; 80% to pass.","Scored quiz"),
 ("7. Summary + job aid","Recap + download the 1-page job aid.","Download button"),
]
def storyboard():
    p=Doc(format="Letter",unit="mm"); p.set_auto_page_break(True,margin=14); p.set_margins(16,14,16); p.add_page()
    p.banner("Adverse Event Reporting - Storyboard","Microlearning (~10 min) | self-paced eLearning")
    p.set_font("Helvetica","",9.8)
    p.multi_cell(0,5,"Frameworks: ADDIE | Bloom's | Mager objectives | Kirkpatrick evaluation. "
                     "Terminal objective: given a realistic scenario, correctly decide if an event "
                     "is reportable and identify the first reporting step (80% accuracy).")
    p.ln(2)
    # table header
    widths=[34,96,42]; head=["Screen","On screen","Interaction"]
    p.set_font("Helvetica","B",9.5); p.set_fill_color(*NAVY); p.set_text_color(255,255,255)
    for w,htxt in zip(widths,head): p.cell(w,7,htxt,border=0,fill=True)
    p.ln(7); p.set_text_color(*DARK)
    for i,(s,on,inter) in enumerate(SCREENS):
        fill = (i%2==1)
        if fill: p.set_fill_color(*LIGHT)
        x0=p.get_x(); y0=p.get_y()
        # compute row height from the longest wrapped cell
        p.set_font("Helvetica","",9)
        # render with multi_cell per column, tracking max height
        ystart=p.get_y()
        p.set_font("Helvetica","B",9)
        p.multi_cell(widths[0],5,s,border=0,new_x="RIGHT",new_y="TOP",fill=fill,max_line_height=5)
        p.set_xy(x0+widths[0],ystart); p.set_font("Helvetica","",9)
        p.multi_cell(widths[1],5,on,border=0,new_x="RIGHT",new_y="TOP",fill=fill,max_line_height=5)
        ymid=p.get_y()
        p.set_xy(x0+widths[0]+widths[1],ystart)
        p.multi_cell(widths[2],5,inter,border=0,new_x="LMARGIN",new_y="TOP",fill=fill,max_line_height=5)
        rowh=max(10, ymid-ystart, p.get_y()-ystart)
        p.set_y(ystart+rowh)
    p.ln(3); p.sec("Evaluation (Kirkpatrick)")
    for t in ["L1 Reaction: 2-question usefulness survey.",
              "L2 Learning: knowledge-check score (>=80%).",
              "L3 Behavior: 60-day manager checklist - are reports filed correctly?",
              "L4 Results: trend in report volume/quality vs. baseline."]:
        p.li(t)
    p.output(f"{DIR}/storyboard.pdf"); print("wrote storyboard.pdf")


job_aid(); storyboard()
