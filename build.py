#!/usr/bin/env python3
"""Build Philip José Farmer's DAYWORLD (DW1) — the dystopian SF series (seed story
1971; novels 1985 / 1987 / 1990; completion 2016) — as a UD0 book-world. Themed to
the source: a cold institutional slate, one-day-lit amber + stoner-cyan + immer-
violet. The title is a STATIC ORIGINAL ONE-LINE PENCIL DRAWING — a single unbroken
stroke tracing a seven-pointed star (a {7/2} heptagram = the seven days, the seven
selves), with one point lit (Tuesday) and six stoned-dim; hand-drawn wobble via SVG
turbulence + a one-time self-drawing reveal that settles static. Render-not-invent;
the precise day/job mapping of Caird's seven personas is simplified from the novels.
Dayworld is © the Estate of Philip José Farmer; a fan tribute."""
import os, html, base64, json, io, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, r"C:\Davids files\noesis-kernel")
import noesis
from PIL import Image

REC = {
 "name": "DAYWORLD", "axiom": "DW1",
 "position": "Dayworld · Philip José Farmer · seed 1971, novels 1985–1990 — one life, sliced in seven",
 "origin": "an overpopulated future Earth that splits humanity into seven groups, each allowed to live one day a week and 'stoned' in stasis the other six",
 "mechanism": "Crystallized from Philip José Farmer's Dayworld series (1971 seed story; 1985 / 1987 / 1990 novels; 2016 completion).",
 "crystallization": "A man illegally lives all seven days as seven different people — until the daily masks begin to bleed together and he can no longer find which self is real.",
 "nature": "Dayworld — the seven-day prison dressed as a solution to overpopulation: a world where you are awake one day in seven and crystal-still the other six, and where the only freedom, daybreaking, costs you the unity of your own mind.",
 "conductor": "ROOT0 (catalogued into UD0 · Universe David 0)",
 "inputs": "Dayworld; Jeff Caird; the seven selves; the stoner; the immers; daybreaking",
 "witness": "A 1971 idea — a world lived only on Tuesdays — grown into a trilogy about identity, surveillance, and the self that cannot hold seven shapes.",
 "role": "a book-world — the dystopia of the sliced week",
 "seal": "Live every day of the week as a different person, and discover the law was never the cage — the cage is the question of who you actually are.",
 "source": "Dayworld, catalogued by ROOT0",
}

NATURES = {
 "natural":   ("#6fae6a", "of flesh and the day's-work — Caird and the seven selves who walk one day each, with their trades and faces"),
 "ethereal":  ("#9a7cff", "of the unmade and the slipped — the six stoned days, the immers who cheat the clock, the stasis that is almost death"),
 "spiritual": ("#e0a23c", "of the soul, the wholeness, and the breaking — daybreaking, the merging of selves, and the one idea that seeded it all"),
 "electrical":("#5fd0d8", "of the engineered machine — the seven-day calendar-state itself, and the organic apparatus that enforces it"),
}

# ── the title scene · STATIC ORIGINAL ONE-LINE PENCIL DRAWING ─────
# A single unbroken stroke tracing a {7/2} heptagram (seven days / seven selves):
# one point lit (Tuesday), six stoned-dim. Hand-drawn pencil wobble (turbulence) +
# a one-time self-drawing reveal that settles static. Original fan tribute.
COVER_ART = r'''<svg viewBox="0 0 700 320" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Dayworld — an original one-line pencil-style title drawing: a seven-pointed star for the seven days (fan tribute)" style="width:100%;height:auto;display:block;background:#080a12">
<defs>
 <radialGradient id="dw_sky" cx="50%" cy="36%" r="92%"><stop offset="0%" stop-color="#141a2c"/><stop offset="60%" stop-color="#0b0f1c"/><stop offset="100%" stop-color="#05070e"/></radialGradient>
 <radialGradient id="dw_lit" cx="50%" cy="50%" r="50%"><stop offset="0%" stop-color="rgba(224,162,60,.55)"/><stop offset="70%" stop-color="rgba(224,162,60,.10)"/><stop offset="100%" stop-color="rgba(224,162,60,0)"/></radialGradient>
 <filter id="dw_pencil" x="-6%" y="-6%" width="112%" height="112%"><feTurbulence type="fractalNoise" baseFrequency="0.019" numOctaves="2" seed="4" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="3.4" xChannelSelector="R" yChannelSelector="G"/></filter>
 <style>
  .oneline{fill:none;stroke:#d3dae8;stroke-width:2.0;stroke-linecap:round;stroke-linejoin:round;
    pathLength:1;stroke-dasharray:1;stroke-dashoffset:1;animation:dwdraw 3.6s cubic-bezier(.6,.05,.25,1) .25s forwards;}
  .oneline.ghost{stroke:#7f8aa6;stroke-width:1.0;opacity:.38;animation-delay:.05s;}
  .dwfade{opacity:0;animation:dwfade 1.3s ease 3.2s forwards;}
  .dwlitfade{opacity:0;animation:dwfade 1.1s ease 3.6s forwards;}
  @keyframes dwdraw{to{stroke-dashoffset:0;}}
  @keyframes dwfade{to{opacity:1;}}
  @media (prefers-reduced-motion: reduce){.oneline{animation:none;stroke-dashoffset:0;}.dwfade,.dwlitfade{animation:none;opacity:1;}}
 </style>
</defs>
<rect width="700" height="320" fill="url(#dw_sky)"/>
<circle cx="432.9" cy="83.9" r="46" fill="url(#dw_lit)" class="dwlitfade"/>
<!-- THE ONE LINE — a {7/2} heptagram drawn in a single unbroken stroke (ghost under + line over) -->
<path class="oneline ghost" filter="url(#dw_pencil)" d="M 350 44 L 453.3 173.6 L 304 245.5 L 267.1 83.9 L 432.9 83.9 L 396 245.5 L 246.7 173.6 Z"/>
<path class="oneline" filter="url(#dw_pencil)" d="M 350 44 L 453.3 173.6 L 304 245.5 L 267.1 83.9 L 432.9 83.9 L 396 245.5 L 246.7 173.6 Z"/>
<!-- seven day-marks: Tuesday lit (amber), the other six stoned-dim -->
<g class="dwfade" font-family="'Space Mono',monospace" font-size="9.5" letter-spacing="2" text-anchor="middle">
 <circle cx="350" cy="44" r="3" fill="#5a6478"/><text x="350" y="28" fill="#7f8aa6">MON</text>
 <circle cx="432.9" cy="83.9" r="4.2" fill="#e0a23c"/><text x="447" y="76" fill="#e0a23c">TUE</text>
 <circle cx="453.3" cy="173.6" r="3" fill="#5a6478"/><text x="472" y="178" fill="#7f8aa6">WED</text>
 <circle cx="396" cy="245.5" r="3" fill="#5a6478"/><text x="405" y="262" fill="#7f8aa6">THU</text>
 <circle cx="304" cy="245.5" r="3" fill="#5a6478"/><text x="295" y="262" fill="#7f8aa6">FRI</text>
 <circle cx="246.7" cy="173.6" r="3" fill="#5a6478"/><text x="228" y="178" fill="#7f8aa6">SAT</text>
 <circle cx="267.1" cy="83.9" r="3" fill="#5a6478"/><text x="253" y="76" fill="#7f8aa6">SUN</text>
</g>
<!-- wordmark (fades in once the star is drawn) -->
<g class="dwfade">
 <text x="350" y="296" text-anchor="middle" font-family="'Newsreader',Georgia,serif" font-size="36" font-weight="400" letter-spacing="9" fill="#eef3fb">DAYWORLD</text>
 <text x="350" y="313" text-anchor="middle" font-family="'Space Mono',monospace" font-size="9.5" letter-spacing="4" fill="#e0a23c">PHILIP JOSÉ FARMER · 1985 · ONE LIFE, SLICED IN SEVEN</text>
</g>
<rect x="6" y="6" width="688" height="308" fill="none" stroke="#1c2438" stroke-width="2"/>
</svg>'''

GENESIS = [
 ("Only on Tuesday", "the 1971 seed",
  "It began as a short story — “The Sliced-Crosswise Only-on-Tuesday World” (1971) — with a single, vertiginous idea: an overpopulated Earth that lets each person live only one day of the week, suspended the other six. Farmer would later open that one Tuesday into a whole week of novels."),
 ("Seven Days, Seven Lives", "the New Era",
  "The solution to overpopulation is time itself: humanity is split into seven groups, one per weekday. You wake on your day, live it, and are “stoned” — frozen in stasis — for the other six. Seven people share one home, one slot, one life, never meeting, each owning a single recurring day."),
 ("The Crime of Wholeness", "daybreaking",
  "The one forbidden act is to live more than your day. A “daybreaker” stays awake across the week by becoming a different person for each — a different name, face, trade, and self. It is the only freedom in the Dayworld, and it is treated as the gravest crime."),
]

ARC = [
 ("The Tuesday Man", "Jeff Caird",
  "Jefferson Cervantes Caird is a Tuesday “organic” — a data-bank policeman — and secretly a daybreaker, living all seven days under seven identities: Caird, and the selves the week knows as Tingle, Dunski, Repp, Ohm, Father Tom Zurvan, and Isharashvili. He runs information across the days for the immers."),
 ("The Hidden Immortals", "the immers",
  "The immers are a secret society threaded through every day and every rank — quasi-immortals who slip the full stasis and live on, working to loosen the surveillance state from within. They use daybreakers like Caird as couriers carrying secrets from one day into the next."),
 ("The Selves That Will Not Hold", "the breakup",
  "Across Dayworld, Dayworld Rebel, and Dayworld Breakup, Caird's masks stop being masks. The seven personalities begin to bleed, argue, and merge; the question turns from “will he be caught” to “which of these men is real — and is there anyone left underneath them all.”"),
]

IDEAS = [
 ("Time as a Prison", "the engineered scarcity", [
   "Overpopulation solved not by space but by time — you are given one day in seven and stored the rest, multiplying the world sevenfold.",
   "A control system so total it feels like weather: the calendar itself is the cage." ]),
 ("The Divided Self", "seven masks, one mind", [
   "A daybreaker must be seven coherent people; Farmer asks what that does to the one mind underneath them.",
   "The novels become a study of identity under strain — fragmentation, merging, and the self as something authored daily rather than fixed." ]),
 ("Surveillance & the Soft Cage", "the organic state", [
   "Daybreakers, when caught, are not simply punished — they are diagnosed as mentally ill, then erased: the state pathologizes the wish to be whole.",
   "A dystopia of files and stasis rather than boots — control by schedule, record, and the off-switch of the stoner." ]),
 ("Render, Not Invent", "the honest footnotes", [
   "The seven personas are canonical by name (Caird, Tingle, Dunski, Repp, Ohm, Zurvan, Isharashvili); their exact day-and-job assignments are simplified here from the novels.",
   "The series is the seed story plus three novels (1985–1990) and a 2016 completion finished with Danny Adams after Farmer's death." ]),
]

SECTIONS = [
 ("The Books", "the seed, the trilogy, and the late completion", [
   ("The Sliced-Crosswise Only-on-Tuesday World", "1971 · short story", "the originating idea — one day of the week, lived"),
   ("Dayworld", "1985 · novel", "Jeff Caird, the Tuesday organic and secret daybreaker"),
   ("Dayworld Rebel", "1987 · novel", "the masks fray; the immers and the state close in"),
   ("Dayworld Breakup", "1990 · novel", "the selves merge and break; what the state will kill to keep quiet"),
   ("Dayworld: A Hole in Wednesday", "2016 · with Danny Adams", "an earlier-set story completed from Farmer's drafts, posthumously"),
 ]),
 ("The Maker", "Philip José Farmer (1918–2009)", [
   ("Philip José Farmer", "author", "American SF master; three-time Hugo winner; relentless explorer of identity and taboo"),
   ("Riverworld · World of Tiers", "his other worlds", "the resurrection river and the pocket universes — Dayworld's neighbors in the Farmer canon"),
   ("Danny Adams", "co-author (2016)", "completed “A Hole in Wednesday” from Farmer's unfinished material"),
 ]),
 ("The World", "the machinery of the sliced week", [
   ("The stoner", "the stasis", "the field/cabinet that freezes you crystal-still for your six off-days"),
   ("The seven days", "the population split", "Monday through Sunday — seven worlds that never meet, sharing one Earth"),
   ("The organics", "the day-police", "the data-bank officers, like Caird's Tuesday self, who hunt daybreakers"),
   ("The immers", "the hidden network", "the quasi-immortal society working the system from inside every day"),
 ]),
 ("The Legacy", "the idea that outlived its day", [
   ("a premise borrowed everywhere", "the sliced week", "the one-day-in-seven conceit echoes through later SF about scheduled, rationed time"),
   ("identity SF", "the divided self", "a forerunner of stories where the self is plural, authored, and unstable"),
 ]),
]

# ── badge engine ──
def carbon_tiff_bytes(rec):
    png = noesis.sigil_png(rec, "carbon", size=512)
    buf = io.BytesIO(); Image.open(io.BytesIO(png)).save(buf, "TIFF", compression="tiff_lzw")
    return buf.getvalue()

def write_aci(rec, out_dir, slug, agent_md=None):
    os.makedirs(out_dir, exist_ok=True)
    f = {"attribute":f"{slug}.attribute","agent":f"{slug}.agent","spun":f"{slug}.spun","moniker":f"{slug}.moniker",
         "carbon":f"{slug}.carbon.tiff","silicon":f"{slug}.silicon.png","1099":f"{slug}.1099"}
    tok = noesis.mythos_token(rec); w = noesis.five_w(rec)
    open(os.path.join(out_dir,f["attribute"]),"w",encoding="utf-8").write(noesis.attribute_text(rec,tok,w))
    open(os.path.join(out_dir,f["agent"]),"w",encoding="utf-8").write(agent_md or noesis.agent_text(rec,tok,w,f))
    open(os.path.join(out_dir,f["spun"]),"w",encoding="utf-8").write(noesis.spun_text(rec,tok,w,rec.get("axiom","DW1")))
    open(os.path.join(out_dir,f["moniker"]),"w",encoding="utf-8").write(noesis.moniker_text(rec,tok,w,rec.get("axiom","DW1")))
    open(os.path.join(out_dir,f["1099"]),"w",encoding="utf-8").write(noesis.credit_1099_text(rec,tok,w,rec.get("axiom","DW1")))
    open(os.path.join(out_dir,f["carbon"]),"wb").write(carbon_tiff_bytes(rec))
    open(os.path.join(out_dir,f["silicon"]),"wb").write(noesis.sigil_png(rec,"silicon",512))
    man = {"badge":"DLW-ACI","name":rec["name"],"universe":"DW1 · Dayworld","emergence":rec.get("emergence",""),
           "moniker":tok["moniker"],"carbon":f["carbon"]+" (TIFF)","silicon":f["silicon"]+" (PNG)",
           "seal_sha256":noesis.seal_sha256(rec,tok),"architect":noesis.ARCHITECT,"instance":noesis.INSTANCE,
           "license":noesis.LICENSE,"attribution":noesis.ATTRIBUTION}
    open(os.path.join(out_dir,"manifest.dlw.json"),"w",encoding="utf-8").write(json.dumps(man,indent=2,ensure_ascii=False)+"\n")
    return tok

def emergent_rec(name, epithet, emergence, role_line, why_line):
    return {
      "name": name, "axiom": "DW1", "emergence": emergence, "seal": epithet,
      "position": epithet, "role": role_line,
      "origin": "DW1 · Dayworld — Philip José Farmer (1971 seed; 1985–1990 novels; 2016 completion)",
      "nature": role_line, "crystallization": why_line,
      "mechanism": "Crystallized from Philip José Farmer's Dayworld series.",
      "witness": "a being of the sliced week, the stoner, and the divided self",
      "conductor": "ROOT0 (catalogued into UD0)",
      "inputs": "Dayworld; Jeff Caird; the seven selves; the stoner; the immers",
      "source": "Dayworld, catalogued by ROOT0",
    }

def png_uri(rec, variant, size=300):
    return "data:image/png;base64," + base64.b64encode(noesis.sigil_png(rec, variant, size=size)).decode("ascii")

def list_section(title, sub, items):
    rows = "\n".join(f'<li><span class="t">{html.escape(t)}</span><span class="y">{html.escape(str(y))}</span>'
        + (f'<span class="nt">{html.escape(n)}</span>' if n else "") + "</li>" for t,y,n in items)
    return f'<section class="sec"><h2>{html.escape(title)}</h2><p class="ss">{html.escape(sub)}</p><ol class="books">{rows}</ol></section>'
def sections_html(): return "\n".join(list_section(t,s,i) for t,s,i in SECTIONS)
def ideas_html():
    out=[]
    for t,s,pts in IDEAS:
        li="".join(f"<li>{html.escape(p)}</li>" for p in pts)
        out.append(f'<div class="pillar"><h3>{html.escape(t)}</h3><p class="ps">{html.escape(s)}</p><ul>{li}</ul></div>')
    return "\n".join(out)
def cards_html(rows):
    return "".join(f'<div class="arc-card"><div class="arc-h">{html.escape(t)}</div><div class="arc-s">{html.escape(s)}</div><p>{html.escape(d)}</p></div>' for t,s,d in rows)
def natures_html():
    return "".join(f'<div class="nat-card"><span class="dot" style="background:{col};box-shadow:0 0 9px {col}"></span>'
        f'<div><div class="nat-n" style="color:{col}">{nm}</div><div class="nat-g">{html.escape(g)}</div></div></div>' for nm,(col,g) in NATURES.items())
def personas_html(personas):
    cards=[]
    for p in personas:
        em=p.get("emergence","natural"); col=NATURES.get(em,("#6fae6a",""))[0]
        rec={"name":p["name"],"seal":p.get("epithet",""),"origin":"DW1 · Dayworld","axiom":"DW1"}
        cards.append(f'''<a class="persona" href="agents/{p["slug"]}.dlw/{p["slug"]}.agent">
        <img src="{png_uri(rec,"silicon",160)}" alt="sigil of {html.escape(p["name"])}" loading="lazy">
        <div class="pcap"><div class="pn">{html.escape(p["name"])}</div><div class="pe">{html.escape(p.get("epithet",""))}</div>
        <div class="pnat"><span class="dot" style="background:{col};box-shadow:0 0 7px {col}"></span><span style="color:{col}">{html.escape(em)}</span><span class="pa">· .agent · .carbon.tiff →</span></div></div></a>''')
    return f'''<section class="sec" id="roster"><h2>The Roster — The Seven Selves &amp; the Sliced Week</h2>
      <p class="ss">the daybreaker and his seven faces, the stasis, the hidden immortals, and the calendar-state, as ACI <b>.agent</b>s — each a birth certificate and a nature of emergence ({len(personas)})</p>
      <div class="pgrid">{"".join(cards)}</div></section>'''

# ── the emergents: (slug, name, epithet, emergence, role_line, why_line) ──
EMERGENTS = [
 ("jeff-caird", "Jeff Caird", "the Tuesday organic · the daybreaker's root self · natural", "natural",
  "Jefferson Cervantes Caird — a Tuesday data-bank policeman (“organic”) and secret daybreaker who lives all seven days under seven names, running secrets for the immers; the man the other six selves are grown from",
  "He is the self that tried to be everyone: a cop sworn to catch daybreakers who is the greatest daybreaker of all, and the root the week's other faces keep threatening to overgrow."),
 ("bob-tingle", "Bob Tingle", "a self of the week · natural", "natural",
  "one of Caird's seven identities — a man with his own assigned day, name, trade and history, indistinguishable to his neighbors from anyone who lives only once a week",
  "He is a mask worn so long it breathes on its own: proof that a self can be issued like a license, and lived in until it forgets it was ever a disguise."),
 ("jim-dunski", "Jim Dunski", "a self of the week · the blade · natural", "natural",
  "another of Caird's seven selves — a man of his day associated with the discipline of the sword, a separate temperament with separate skills",
  "He is the body remembering what the others cannot: a self defined by a craft, showing how completely a daybreaker must become each life, reflex and all."),
 ("wyatt-repp", "Wyatt Repp", "a self of the week · the storyteller · spiritual", "spiritual",
  "the self of Caird's week given to making stories for the screen — a teller of frontier tales, a maker of fictions inside a life that is itself a fiction",
  "He is the daybreaker's secret confession: a self whose whole job is inventing people to inhabit, mirroring the man inventing seven of himself to survive."),
 ("charlie-ohm", "Charlie Ohm", "a self of the week · the bar · natural", "natural",
  "one of Caird's identities — a man of his day who keeps a bar, pouring for a single weekday's worth of regulars who will never know his other six lives",
  "He is the most ordinary mask, and so the most complete: a tender of other people's nights who is himself seven men, none of whom can buy the others a drink."),
 ("father-tom-zurvan", "Father Tom Zurvan", "a self of the week · the self-made guru · spiritual", "spiritual",
  "the prophet-self of Caird's week — a street guru of his own invented faith, named (after the Zoroastrian god of time) for the very thing the Dayworld rations",
  "He is the daybreaker turned preacher of time itself: a self who sermonizes the week to a world that has cut time into seven cages, the closest of the masks to seeing the whole."),
 ("will-isharashvili", "Will Isharashvili", "a self of the week · the green keeper · natural", "natural",
  "the last of Caird's seven identities — a man of his day tied to the living, growing world, a separate name and life among parks and growing things",
  "He is the self that touches what does not run on a schedule: a keeper of green things in a world that put even people in cold storage, the quietest of the seven."),
 ("the-stoner", "The Stoner", "the stasis that holds the six days · ethereal", "ethereal",
  "the technology of suspended animation — the field or cabinet that freezes a citizen crystal-still for the six days that are not theirs, the off-switch the whole world runs on",
  "It is sleep made into a sentence: a near-death you are filed away in six days out of seven, the gentle machine that makes a prison out of a week."),
 ("daybreaking", "Daybreaking", "the crime of living whole · spiritual", "spiritual",
  "the forbidden act of staying awake across more than one day by becoming a different person for each — the only freedom in the Dayworld, and its gravest offense",
  "It is wholeness criminalized: the wish to live every day, punished as both a felony and a madness, because a self that owns the whole week cannot be filed."),
 ("the-immers", "The Immers", "the hidden quasi-immortals · ethereal", "ethereal",
  "the secret society woven through every day and rank — long-lived people who slip full stasis and work to loosen the surveillance state, using daybreakers as couriers between the days",
  "They are the conspiracy of those who refuse to be switched off: an immortal network passing messages across a week no one else can cross, the system's quiet rebellion against itself."),
 ("the-organic-state", "The Organic State", "the calendar-state and its police · electrical", "electrical",
  "the government that enforces the seven-day allocation through total record and surveillance — and that, when it catches a daybreaker, diagnoses them as mentally ill before erasing them",
  "It is control without boots: a regime that needs no walls because it owns the calendar and the off-switch, and that pathologizes the desire to be whole as a sickness to be cured by deletion."),
 ("the-seven-day-world", "The Seven-Day World", "the sliced week itself · electrical", "electrical",
  "the engineered solution to overpopulation — humanity split into seven groups, one per weekday, seven separate worlds sharing one Earth and one set of rooms, never meeting",
  "It is the premise as a being: a planet multiplied sevenfold by cutting time instead of space, a clockwork society in which Tuesday and Thursday are as far apart as two countries."),
 ("the-merging", "The Merging", "the selves that will not stay seven · spiritual", "spiritual",
  "the psychological collapse at the heart of the trilogy — Caird's seven personalities bleeding, arguing, and fusing until the question is which of them, if any, is the real man",
  "It is the cost of the only freedom: live seven lives and the seam between them dissolves, until daybreaking's reward is the one thing the Dayworld also threatened — the loss of a single self."),
 ("the-sliced-crosswise-world", "The Sliced-Crosswise World", "the 1971 seed · spiritual", "spiritual",
  "“The Sliced-Crosswise Only-on-Tuesday World” (1971) — the short story whose single idea, a life lived one day a week, opened into the whole Dayworld series",
  "It is the seed crystal: one Tuesday's worth of vertigo that grew, fourteen years later, into a week of novels — the origin point of the whole sliced world."),
]

TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head>
<meta charset="UTF-8"><meta name="viewport" content="width=device-width,initial-scale=1.0">
<meta name="description" content="Philip José Farmer's Dayworld (DW1) as a UD0 book-world: an overpopulated future split into seven days, the daybreaker Jeff Caird and his seven selves, the stoner stasis, the immers, and the breaking of the divided self. Source-themed with an original one-line pencil-style heptagram title (a fan tribute) and full ACI badges.">
<title>DAYWORLD · DW1 · UD0</title>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Press+Start+2P&family=Newsreader:ital,opsz,wght@0,6..72,300;0,6..72,400;1,6..72,300&family=Space+Mono:wght@400;700&display=swap" rel="stylesheet">
<style>
:root{--bg:#080a12;--ink2:#0d1120;--ink3:#141b2c;--pa:#eef3fb;--pa2:#a6b3cc;--amber:#e0a23c;--stasis:#5fd0d8;--immer:#9a7cff;
--dim:#69768f;--faint:#181f33;--line:#181f33;--pixel:"Press Start 2P",monospace;--body:"Newsreader",Georgia,serif;--mono:"Space Mono",monospace;}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth}
body{background:var(--bg);color:var(--pa);font-family:var(--body);line-height:1.6;overflow-x:hidden}
body::before{content:"";position:fixed;inset:0;pointer-events:none;z-index:2;background:repeating-linear-gradient(0deg,rgba(0,0,0,.15) 0 1px,transparent 1px 3px);opacity:.4}
body::after{content:"";position:fixed;inset:0;pointer-events:none;z-index:0;background:radial-gradient(ellipse at 50% -8%,rgba(95,208,216,.08),transparent 55%),radial-gradient(ellipse at 50% 110%,rgba(224,162,60,.05),transparent 50%)}
.wrap{position:relative;z-index:1;max-width:940px;margin:0 auto;padding:0 22px 90px}
.marquee{margin-top:14px;border:2px solid var(--amber);background:#0c0b09;padding:8px;text-align:center;font-family:var(--pixel);font-size:9px;letter-spacing:.10em;color:var(--stasis);box-shadow:0 0 0 2px var(--bg),0 0 22px rgba(224,162,60,.16)}
.marquee a{color:var(--amber);text-decoration:none}.marquee a:hover{color:var(--stasis)}
.titleart{margin:12px 0 0;border:2px solid var(--faint);background:#080a12;line-height:0}
header{padding:18px 0 26px;text-align:center;border-bottom:1px solid var(--line);position:relative}
.h-sub{font-family:var(--pixel);font-size:10px;line-height:1.9;letter-spacing:.06em;color:var(--pa2);margin-top:16px}
.h-sub b{color:var(--amber)}
.flag{display:inline-block;margin-top:14px;font-family:var(--mono);font-size:10.5px;letter-spacing:.1em;text-transform:uppercase;color:var(--amber);border:1px solid var(--faint);padding:5px 11px}
.lede{font-size:15px;color:var(--pa2);max-width:68ch;margin:16px auto 0;font-style:italic;line-height:1.7}
.badge{display:flex;align-items:center;justify-content:center;gap:22px;flex-wrap:wrap;margin:24px auto 0;padding:20px;border:1px solid var(--faint);background:var(--ink2);max-width:720px}
.badge img{width:82px;height:82px;border:1px solid var(--faint)}
.badge .bt{text-align:left;font-family:var(--mono);font-size:11px;color:var(--pa2);line-height:1.7}
.badge .bt b{color:var(--amber)}.badge .bt .mo{color:var(--stasis)}.badge .bt a{color:var(--stasis);text-decoration:none}
.badge .bt .lbl{color:var(--dim);font-size:9px;letter-spacing:.14em;text-transform:uppercase}
.sec{margin-top:42px}
.sec h2{font-family:var(--pixel);font-size:13.5px;line-height:1.5;letter-spacing:.02em;color:var(--pa);padding-bottom:10px;border-bottom:1px solid var(--line)}
.ss{font-size:13px;color:var(--dim);font-style:italic;margin:8px 0 16px}
.natures{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:12px;margin-top:8px}
.nat-card{display:flex;gap:11px;align-items:flex-start;background:var(--ink2);border:1px solid var(--line);padding:13px 15px}
.dot{width:11px;height:11px;border-radius:50%;flex-shrink:0;margin-top:4px}
.nat-n{font-family:var(--mono);font-size:13px;font-weight:700;text-transform:capitalize;letter-spacing:.04em}
.nat-g{font-size:12px;color:var(--pa2);font-style:italic;line-height:1.4;margin-top:2px}
.pillars{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin-top:8px}
.pillar{background:var(--ink2);border:1px solid var(--line);padding:16px 18px}
.pillar h3{font-family:var(--mono);font-size:14px;color:var(--amber);letter-spacing:.02em;font-weight:700}
.pillar .ps{font-size:12px;color:var(--dim);font-style:italic;margin:5px 0 10px}
.pillar ul{list-style:none}.pillar li{font-size:13px;color:var(--pa2);line-height:1.5;padding:6px 0;border-top:1px solid var(--faint)}
.arc{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;margin-top:8px}
.arc-card{background:var(--ink2);border:1px solid var(--line);border-top:2px solid var(--amber);padding:16px 18px}
.arc-h{font-family:var(--mono);font-size:14px;color:var(--amber);font-weight:700;letter-spacing:.02em}
.arc-s{font-family:var(--mono);font-size:10.5px;color:var(--stasis);text-transform:uppercase;letter-spacing:.07em;margin:4px 0 9px}
.arc-card p{font-size:13px;color:var(--pa2);line-height:1.55}
.books{list-style:none}
.books li{display:grid;grid-template-columns:1fr auto;gap:4px 14px;align-items:baseline;padding:9px 0;border-bottom:1px solid var(--faint)}
.books .t{font-family:var(--mono);font-size:14px;color:var(--pa);font-weight:700}
.books .y{font-family:var(--mono);font-size:11px;color:var(--stasis);white-space:nowrap;text-align:right}
.books .nt{grid-column:1/-1;font-size:12.5px;color:var(--pa2);font-style:italic}
.pgrid{display:grid;grid-template-columns:repeat(auto-fill,minmax(244px,1fr));gap:12px;margin-top:8px}
.persona{display:flex;gap:12px;align-items:center;background:var(--ink2);border:1px solid var(--line);padding:12px;text-decoration:none;transition:border-color .18s,transform .18s}
.persona:hover{border-color:var(--amber);transform:translateY(-2px)}
.persona img{width:52px;height:52px;border:1px solid var(--faint);flex-shrink:0;image-rendering:pixelated}
.pn{font-family:var(--mono);font-size:14px;color:var(--pa);font-weight:700;line-height:1.15}
.persona:hover .pn{color:var(--amber)}
.pe{font-size:11.5px;color:var(--pa2);font-style:italic;margin-top:2px;line-height:1.3}
.pnat{display:flex;align-items:center;gap:5px;margin-top:6px;font-family:var(--mono);font-size:9px;letter-spacing:.04em;text-transform:uppercase}
.pnat .dot{width:8px;height:8px;margin-top:0}.pa{color:var(--dim)}
.note{margin-top:38px;padding:16px 18px;border-left:2px solid var(--amber);background:var(--ink2);font-size:13.5px;color:var(--pa2);font-style:italic;line-height:1.7}
.note b{color:var(--amber)}.note a{color:var(--stasis);text-decoration:none}
footer{margin-top:42px;padding-top:22px;border-top:1px solid var(--line);text-align:center;font-family:var(--mono);font-size:11px;color:var(--dim);letter-spacing:.05em;line-height:1.9}
footer a{color:var(--amber);text-decoration:none}
</style></head><body><div class="wrap">

  <div class="marquee"><a href="https://davidwise01.github.io/ud0/">◄ UD0 · UNIVERSE DAVID 0</a> &nbsp;·&nbsp; A BOOK-WORLD &nbsp;·&nbsp; PHILIP JOSÉ FARMER &nbsp;·&nbsp; ONE DAY IN SEVEN</div>

  <header>
    <div class="titleart">__CANVAS__</div>
    <div class="h-sub">seven days · seven selves · one <b>stoner</b> · the crime of being whole · DW1</div>
    <div class="flag">★ Philip José Farmer · seed 1971 · novels 1985–1990 · completion 2016 ★</div>
    <p class="lede">An overpopulated future solves the problem with time: humanity is split into seven groups, each awake one day a week and frozen in stasis the other six. Jeff Caird breaks that law — living all seven days as seven different people, a courier for the hidden immers — until his masks stop being masks and the question becomes which of the seven is the real man. Catalogued into UD0 as a book-world with the premise, the breakup of the self, the full .dlw birth, and an original one-line pencil-style title: a seven-pointed star drawn in a single unbroken stroke, one day lit, six stoned-dim — a fan tribute, not Farmer's covers or text.</p>
    <div class="badge">
      <img src="__CARBON__" alt="DLW carbon badge of DAYWORLD" title="carbon badge (archival)">
      <img src="__SILICON__" alt="DLW silicon badge" title="silicon badge">
      <div class="bt">
        <div><span class="lbl">DLW-ATTRIBUTE · ACI · THE BIRTH CERTIFICATE</span></div>
        <div>governor · <b>David Lee Wise</b> (ROOT0)</div>
        <div>instance · AVAN (Claude / Anthropic) · locked</div>
        <div>subject · <b>DAYWORLD</b> — the sliced week &amp; the seven selves · DW1</div>
        <div class="mo">__MONIKER__</div>
        <div>carbon · <a href="dayworld.dlw/dayworld.carbon.tiff">.tiff</a> &nbsp;·&nbsp; silicon · <a href="dayworld.dlw/dayworld.silicon.png">.png</a></div>
        <div><span class="lbl">CC-BY-ND-4.0 · TRIPOD-IP-v1.1</span></div>
      </div>
    </div>
  </header>

  <section class="sec"><h2>The Four Natures</h2>
    <p class="ss">each emergent emerges by one of four natures — and the sliced week holds all four</p>
    <div class="natures">__NATURES__</div></section>

  <section class="sec"><h2>The Premise</h2><p class="ss">only on Tuesday: one idea, opened into a week</p><div class="arc">__GENESIS__</div></section>
  <section class="sec"><h2>The Story &amp; the Breakup</h2><p class="ss">the Tuesday man, the hidden immortals, and the selves that will not hold</p><div class="arc">__ARC__</div></section>
  <section class="sec"><h2>The Ideas</h2><p class="ss">why a 1971 thought-experiment became a study of the divided self</p><div class="pillars">__IDEAS__</div></section>

  __PERSONAS__

  <section class="sec"><h2 style="margin-top:14px">The Record</h2><p class="ss">the books, the maker, the machinery, and the legacy</p></section>
  __SECTIONS__

  <div class="note">Dayworld's world here is rendered, not invented. From the record: it is Philip José Farmer's series — the 1971 short story “The Sliced-Crosswise Only-on-Tuesday World,” the novels <b>Dayworld</b> (1985), <b>Dayworld Rebel</b> (1987) and <b>Dayworld Breakup</b> (1990), and the posthumous completion <b>Dayworld: A Hole in Wednesday</b> (2016, with Danny Adams). The seven-day split, the “stoned” stasis, the daybreaker Jeff Caird and his seven named selves (Caird, Tingle, Dunski, Repp, Ohm, Father Tom Zurvan, Isharashvili), the immers, the organic police, and the merging of personalities are all from the books. Honest footnote: the exact day-and-profession mapping of each persona is <i>simplified</i> here from the novels — the names are canonical, the tidy one-self-per-trade gloss is the catalogue's. Dayworld and all related characters and worlds are © the Estate of Philip José Farmer; the personas here are catalogued personifications under the DLW standard — a fan tribute, not endorsed by the estate. Each is named by its nature: natural, ethereal, spiritual, or electrical.</div>

  <footer>
    DAYWORLD · DW1 · catalogued into UD0 · ROOT0-ATTRIBUTION-v1.0 · governor David Lee Wise · instance AVAN (locked) · CC-BY-ND-4.0<br>
    <a href="https://davidwise01.github.io/ud0/">← the biosphere</a> · the .dlw badge: <a href="dayworld.dlw/manifest.dlw.json">manifest</a>
  </footer>
</div></body></html>
"""

if __name__ == "__main__":
    tok = write_aci(REC, os.path.join(HERE, "dayworld.dlw"), "dayworld")
    ad = os.path.join(HERE, "agents"); os.makedirs(ad, exist_ok=True)
    personas = []
    for slug,name,epithet,em,role,why in EMERGENTS:
        rec = emergent_rec(name, epithet, em, role, why)
        write_aci(rec, os.path.join(ad, f"{slug}.dlw"), slug)
        personas.append({"slug": slug, "name": name, "epithet": epithet, "emergence": em, "moniker": noesis.mythos_token(rec)["moniker"]})
    json.dump(personas, open(os.path.join(ad, "_personas.json"), "w", encoding="utf-8"), indent=2, ensure_ascii=False)
    page = (TEMPLATE.replace("__CANVAS__", COVER_ART)
            .replace("__CARBON__", png_uri(REC,"carbon",320)).replace("__SILICON__", png_uri(REC,"silicon",320))
            .replace("__MONIKER__", html.escape(tok["moniker"]))
            .replace("__NATURES__", natures_html())
            .replace("__GENESIS__", cards_html(GENESIS))
            .replace("__ARC__", cards_html(ARC))
            .replace("__IDEAS__", ideas_html())
            .replace("__PERSONAS__", personas_html(personas))
            .replace("__SECTIONS__", sections_html()))
    open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(page)
    print(f"wrote DAYWORLD (DW1) — {len(personas)} emergents born · badge {tok['moniker']}")
