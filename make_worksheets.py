#!/usr/bin/env python3
"""Generate printable student worksheets (+ answer keys) for each Open Ed Lab project.
Uses fpdf2 from the resume venv. Run:
  /mnt/c/Users/PanchoSanza/projects/resume/.venv/bin/python make_worksheets.py
"""
from fpdf import FPDF

NAVY=(28,51,98); ACCENT=(45,90,140); GRAY=(110,110,110); DARK=(35,35,35)
BASE="/mnt/c/Users/PanchoSanza/projects/GitHub/open-ed-lab/projects"


class WS(FPDF):
    def footer(self):
        self.set_y(-12)
        self.set_font("Helvetica","I",8); self.set_text_color(*GRAY)
        self.cell(0,5,"Open Ed Lab  -  free to adapt for non-commercial classroom use (CC BY-NC)",align="C")

    def titleblock(self,title,subtitle,meta):
        self.set_fill_color(*NAVY); self.rect(0,0,self.w,27,style="F")
        self.set_xy(self.l_margin,6); self.set_text_color(255,255,255)
        self.set_font("Helvetica","B",16); self.cell(0,8,title,new_x="LMARGIN",new_y="NEXT")
        self.set_x(self.l_margin); self.set_font("Helvetica","I",9.5); self.set_text_color(212,222,236)
        self.cell(0,5,subtitle)
        self.set_y(32); self.set_text_color(*DARK); self.set_font("Helvetica","",10)
        self.cell(0,6,"Name: ____________________________     Date: ____________     Class: ___________",
                  new_x="LMARGIN",new_y="NEXT")
        self.ln(1); self.set_font("Helvetica","I",9); self.set_text_color(*GRAY)
        self.multi_cell(0,4.6,meta); self.set_text_color(*DARK); self.ln(2)

    def sec(self,t):
        self.ln(1.5); self.set_font("Helvetica","B",11.5); self.set_text_color(*ACCENT)
        self.cell(0,6,t,new_x="LMARGIN",new_y="NEXT"); self.set_text_color(*DARK)

    def para(self,t):
        self.set_font("Helvetica","",10.5); self.multi_cell(0,5,t); self.ln(1)

    def task(self,n,t,lines=2):
        if self.get_y()>self.h-30: self.add_page()
        self.set_font("Helvetica","B",10.5); self.set_x(self.l_margin)
        self.cell(6,5.4,f"{n}.")
        self.set_x(self.l_margin+6); self.set_font("Helvetica","",10.5)
        self.multi_cell(0,5.4,t)
        self.set_draw_color(205,210,217); self.set_line_width(0.2)
        for _ in range(lines):
            y=self.get_y()+5.5; self.line(self.l_margin+6,y,self.w-self.r_margin,y); self.ln(8)
        self.ln(1)

    def answer_key(self,items):
        self.add_page()
        self.set_font("Helvetica","B",14); self.set_text_color(*NAVY)
        self.cell(0,9,"Answer Key / Teacher Notes",new_x="LMARGIN",new_y="NEXT")
        self.set_draw_color(*ACCENT); self.set_line_width(0.5)
        self.line(self.l_margin,self.get_y(),self.w-self.r_margin,self.get_y()); self.ln(3)
        self.set_text_color(*DARK)
        for i,(q,a) in enumerate(items,1):
            self.set_x(self.l_margin); self.set_font("Helvetica","B",10.5)
            self.multi_cell(0,5,f"{i}. {q}",new_x="LMARGIN",new_y="NEXT")
            self.set_x(self.l_margin); self.set_font("Helvetica","",10.5); self.set_text_color(*ACCENT)
            self.multi_cell(0,5,f"     {a}",new_x="LMARGIN",new_y="NEXT")
            self.set_text_color(*DARK); self.ln(1.5)


def build(out, title, subtitle, meta, intro, tasks, key):
    pdf=WS(format="Letter",unit="mm")
    pdf.set_auto_page_break(True,margin=16); pdf.set_margins(18,18,18); pdf.add_page()
    pdf.titleblock(title,subtitle,meta)
    pdf.sec("Before you start"); pdf.para(intro)
    pdf.sec("Your tasks")
    for i,(t,lines) in enumerate(tasks,1): pdf.task(i,t,lines)
    pdf.answer_key(key)
    pdf.output(out); print("wrote",out)


# ---------------- CENSUS ----------------
build(
  f"{BASE}/census-population/worksheet.pdf",
  "Population Pyramids & Our Community",
  "U.S. Census / ACS  -  Math & Social Studies  -  Grades 6-9",
  "Dataset: ACS 2022 5-year, Table B01001 (Sex by Age) - South Carolina (REAL, retrieved 2026-06-15). Open Ed Lab.",
  "A population pyramid shows how many people live in a community, split by age group and "
  "sex. Its shape reveals whether a community is growing, aging, or stable - and what "
  "services (schools, jobs, healthcare) it will need. Use the interactive chart on the "
  "lesson page or your teacher's printed data.",
  [("In one sentence, describe the overall SHAPE of the pyramid (wide bottom? narrow top? even?).",2),
   ("Which age group is the LARGEST? Write the group and its approximate percentage.",1),
   ("Compare males and females in the 70+ groups. What do you notice, and why might that be?",2),
   ("Based on the shape, will this community likely need MORE or FEWER schools in 10 years? Cite the data.",3),
   ("Pick another community your teacher provides. Name one way its pyramid differs and what that implies.",3)],
  [("Shape of the pyramid","Answers vary; look for correct reading (e.g., 'fairly even with a slight bulge at 40-59' = mature/stable community)."),
   ("Largest age group","Real SC data: 20-29 is largest (~13.0% of all people: 6.59% male + 6.41% female); 10-19 is a close second (~12.9%)."),
   ("Males vs females 70+","Females outnumber males at older ages (longer average life expectancy)."),
   ("More or fewer schools","Reasoning from the 0-19 share; smaller youth bands -> flat/declining school demand. Must cite a number."),
   ("Compare communities","Answers vary; reward a correct data citation + a reasonable service implication.")]
)

# ---------------- openFDA ----------------
build(
  f"{BASE}/openfda-health-literacy/worksheet.pdf",
  "Reading Public Health Data",
  "openFDA / CDC  -  Health & Data Literacy  -  Grades 8-12",
  "Dataset: openFDA drug adverse-event reports (voluntary, unverified). Open Ed Lab.",
  "openFDA collects reports of side effects people experienced while taking a medication. "
  "IMPORTANT: these are VOLUNTARY reports - they show what was reported, not what a drug "
  "definitely caused, and there is no count of how many people took the drug. Keep that in "
  "mind for every question below.",
  [("Look at the chart of top reported reactions. Which reaction was reported MOST often?",1),
   ("A headline says: 'Drug X caused 10,000 side effects!' Using today's lesson, give TWO reasons that claim is misleading.",3),
   ("What key piece of information would you NEED to actually judge whether a drug is risky? (Hint: a denominator.)",2),
   ("Why might some reactions be OVER-reported and others UNDER-reported?",2),
   ("Write a one-sentence 'responsible' version of the headline in question 2.",2)],
  [("Most-reported reaction","Real openFDA data (all drugs, retrieved 2026-06-15): 'Drug ineffective' (~1,279,723 reports) - note this is NOT a bodily reaction, a great discussion point."),
   ("Two reasons the headline misleads","(1) Reports are voluntary/unverified - not confirmed causation. (2) No denominator - we don't know how many people took it, so a raw count can't show risk."),
   ("Information needed","The number of people who took the drug (exposure/denominator) to compute a RATE, not just a count."),
   ("Over/under-reporting","Scary or well-publicized effects get over-reported; mild or 'expected' effects get under-reported (reporting bias)."),
   ("Responsible rewrite","Answers vary, e.g., 'Drug X had 10,000 voluntarily reported side effects, but without knowing how many people took it we cannot conclude it is dangerous.'")]
)

# ---------------- BLS ----------------
build(
  f"{BASE}/bls-career-explorer/worksheet.pdf",
  "Where the Jobs Are",
  "Bureau of Labor Statistics  -  Economics & Career Readiness  -  Grades 7-12",
  "Dataset: BLS unemployment rate (LNS14000000, REAL, retrieved 2026-06-15) + Occupational Outlook Handbook (bls.gov/ooh). Open Ed Lab.",
  "Two real BLS sources: the U.S. unemployment rate over time (chart on the lesson page) "
  "and the Occupational Outlook Handbook (bls.gov/ooh) for specific careers.",
  [("Using the unemployment chart, what was the rate in 2019? In 2020? What event in 2020 changed it?",2),
   ("By how many percentage points did unemployment rise from 2019 to 2020? Show your subtraction.",2),
   ("From bls.gov/ooh, pick one career. Record its median pay and projected 10-year growth.",2),
   ("Is your career growing FASTER or SLOWER than the average for all jobs? (OOH lists the average.)",1),
   ("Write 2 sentences: given the unemployment trend AND your career's outlook, what is one smart next step for you?",3)],
  [("2019 vs 2020 rate","2019 = 3.7%, 2020 = 8.1%; the COVID-19 pandemic caused widespread layoffs and closures."),
   ("Rise in points","8.1 - 3.7 = 4.4 percentage points."),
   ("Career pay + growth","Answers vary; require a real median pay AND a growth % pulled from the OOH."),
   ("Faster or slower","Answers vary; compare to the all-jobs average (about 3-4%); student should state faster/slower correctly."),
   ("Smart next step","Answers vary; reward a realistic step tied to the data (course, certificate, experience).")]
)

# ---------------- EARTHQUAKES ----------------
build(
  f"{BASE}/earthquakes/worksheet.pdf",
  "Reading Real Earthquake Data",
  "USGS  -  Earth Science & Data Literacy  -  Grades 6-9",
  "Dataset: USGS significant earthquakes, past month (REAL, retrieved 2026-06-15). Open Ed Lab.",
  "These are 15 real earthquake records pulled from the USGS live feed. Real data is "
  "messy on purpose here: one row is not even an earthquake, and two rows describe the "
  "same event. Your job is to read the data AND clean it.",
  [("Which earthquake had the HIGHEST magnitude? Record its magnitude and location.",1),
   ("One row is NOT an earthquake at all. Find it and explain how you could tell.",2),
   ("Two Hawaii rows describe the SAME event with different magnitudes (6.0 and 5.96). What should an analyst do with duplicate readings?",2),
   ("Most of the largest quakes sit around the edge of one ocean. Which ocean, and what is that zone called?",2),
   ("Write a 2-sentence 'data-cleaning memo': which rows would you keep, drop, or merge, and why?",3)],
  [("Highest magnitude","7.8 - 26 km SW of Kablalan, Philippines."),
   ("The non-earthquake row","'Sonic Boom - Eastern Massachusetts' - its magnitude is null/blank, and a sonic boom is not a seismic event."),
   ("Duplicate Hawaii readings","De-duplicate: keep one record (or note both come from one event); never count the same quake twice."),
   ("Ocean / zone","The Pacific Ocean; the 'Ring of Fire' - a belt of plate-boundary activity."),
   ("Data-cleaning memo","Answers vary; should DROP the null sonic boom, MERGE/keep-one of the duplicate Hawaii rows, KEEP the rest, each with reasoning.")]
)

# ---------------- DIGITAL DIVIDE ----------------
build(
  f"{BASE}/digital-divide/worksheet.pdf",
  "The Digital Divide",
  "World Bank  -  Math & Social Studies  -  Grades 7-10",
  "Dataset: World Bank, Individuals using the Internet (% of pop.), US vs World, 2010-2022 (REAL, retrieved 2026-06-15). Open Ed Lab.",
  "These are real World Bank figures for the share of people using the internet, in the "
  "United States vs. the whole World, from 2010 to 2022. Use the chart/table on the lesson "
  "page to answer the questions.",
  [("In 2010, what percent used the internet in the US? In the World?",1),
   ("In 2022, what were the two values? Subtract to find the 2022 gap (US minus World).",2),
   ("The gap was about 43 points in 2010 and about 26 in 2022. Is the digital divide growing or shrinking?",1),
   ("From 2010 to 2022, which grew MORE in percentage points - the US or the World? Show your subtraction for each.",3),
   ("In 2-3 sentences: what might explain the World catching up, and why does internet access matter for students?",3)],
  [("2010 values","US 71.69%, World 28.40%."),
   ("2022 values and gap","US 92.73%, World 67.00%; gap = 92.73 - 67.00 = 25.73 points."),
   ("Growing or shrinking","Shrinking - the gap fell from about 43 points to about 26."),
   ("Which grew more","The World: World +38.6 pts (28.40 -> 67.00) vs US +21.04 pts (71.69 -> 92.73). The World grew more."),
   ("Why catching up / why it matters","Answers vary - mobile phones, cheaper data, infrastructure; access matters for school, jobs, and information.")]
)

# ---------------- LEADING CAUSES OF DEATH (CDC) ----------------
build(
  f"{BASE}/causes-of-death/worksheet.pdf",
  "Reading the Leading Causes of Death",
  "CDC NCHS  -  Health & Math  -  Grades 9-12",
  "Dataset: CDC leading causes of death, United States, 2017 (REAL, retrieved 2026-06-15). Total all causes = 2,813,503. Open Ed Lab.",
  "These are the real top causes of death in the U.S. in 2017. Use them to practice "
  "percentages and to think about what the numbers do - and do not - tell us. (Your "
  "teacher may set norms for discussing sensitive causes.)",
  [("What was the #1 leading cause of death in 2017, and how many deaths?",1),
   ("Add heart disease (647,457) + cancer (599,108). What fraction of all 2,813,503 deaths is that? Round to the nearest percent.",2),
   ("A 'count' says how many; a 'rate' adjusts for population size and age. Why do we need rates to compare two states fairly?",2),
   ("This list is for the WHOLE population. Why might a 16-year-old's biggest risks be different?",2),
   ("Pick any one cause and compute its percent of all deaths. Show your work.",2)],
  [("#1 cause","Heart disease - 647,457 deaths."),
   ("Heart + cancer share","647,457 + 599,108 = 1,246,565; 1,246,565 / 2,813,503 = about 44%."),
   ("Why rates","States differ in how many people live there and their age mix; age-adjusted rates (per 100,000) compare fairly, raw counts do not."),
   ("Why a teen differs","Leading causes skew older (heart disease, cancer, Alzheimer's); a population list is not personal risk - a teen's top risks differ (e.g., unintentional injuries)."),
   ("Percent of a cause","Answers vary; e.g., Stroke 146,383 / 2,813,503 = about 5.2%.")]
)

# ---------------- NEAR-EARTH ASTEROIDS (NASA) ----------------
build(
  f"{BASE}/near-earth-asteroids/worksheet.pdf",
  "How Close Did the Asteroids Come?",
  "NASA NeoWs  -  Space Science & Math  -  Grades 6-9",
  "Dataset: NASA near-earth-object feed, week of 2026-06-15 (REAL, retrieved 2026-06-15). The Moon is about 384,400 km away. Open Ed Lab.",
  "NASA tracks asteroids that pass near Earth. Use the real data on the lesson page. "
  "Remember: the Moon is about 384,400 km away - a handy ruler for 'how close'.",
  [("How many near-Earth objects did NASA list for the week, and which one was flagged 'potentially hazardous'?",1),
   ("The closest, (2015 LM24), missed by 6,951,974 km. Divide by 384,400 to find how many 'Moon distances' that is (round to a whole number).",2),
   ("The hazardous one (470310) missed by 31,218,106 km. Was this pass actually close? Explain what 'potentially hazardous' really means.",3),
   ("Smallest was about 7 m; largest about 1,208 m. About how many times bigger is the largest? Show your division.",2),
   ("In 2-3 sentences: should people worry about these asteroids? Use at least one real number.",3)],
  [("Count + hazardous one","37 objects; 470310 (2007 LB15) was potentially hazardous."),
   ("Closest in Moon distances","6,951,974 / 384,400 = about 18 lunar distances."),
   ("Was it close / meaning","No - 31,218,106 km is about 81 times the Moon's distance. 'Potentially hazardous' classifies the ORBIT (size >= ~140 m and can pass within ~0.05 AU), NOT this single pass; it is not a prediction of impact."),
   ("How many times bigger","1,208 / 7 = about 173 times (accept ~150-175)."),
   ("Should we worry","Answers vary; should reach low immediate concern with a cited number and correct reasoning.")]
)
