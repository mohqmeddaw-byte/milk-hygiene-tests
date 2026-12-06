import json, html, os
D=json.load(open('data.json')); T=D['T']; E=D['E']; N=D['N']
e=html.escape

for q in E:
    q['a']=[x.replace('Add few amounts of Gerber H₂SO₄ carefully down the tube wall.','Add a few amounts of Gerber H₂SO₄ down the tube wall and do NOT mix.').replace('5 ml milk in a test tube, boil in a water bath.','5 ml milk in a test tube, boil in a water bath for 5 minutes.') for x in q['a']]
TB={x['key']:x for x in T}
def ins(t,field,idx,txt): t[field].insert(idx,txt)
# ---- lactometer
t=TB['lac']
t['procedure']=["Pour the mixed milk slowly against the wall of the cylinder (250-500 ml) to avoid air bubbles",
 "Lower the clean lactometer into the milk and let it float freely",
 "When it is stationary (not more than one minute), read the lactometer reading (L.R.) and record the milk temperature",
 "Correct the temperature: °C × 9/5 + 32 = …… °F",
 "Difference in temp. = °F − 60 = …… °F (ignore the negative sign)",
 "Difference in L.R. = temp. difference × 0.1 (add if above 60 °F, subtract if below)",
 "Corrected lactometer reading (C.L.R.) = L.R. ± difference",
 "Specific gravity = C.L.R./1000 + 1"]
t['notes']=["If the question does not name an animal, take the milk as buffalo.","Exam tip from the second sheet: the drawing and its arrows matter most."]
t['table']=True
t['note']='The first sheet leaves the legal values blank; the second sheet gives sp. gr. per animal (table above). The judgement keeps the sheets three branches: normal, water added, partial skimming.'
# ---- gerber
t=TB['ger']
t['procedure']=t['procedure'][:5]+["Centrifuge at 1500 r.p.m. for 3 minutes: the fat is found in the pointed end of the butyrometer as a pale-yellow column"]+t['procedure'][5:]
t['procedure'][-1]="Read the fat column on the graduated neck"
t['result']=["A pale-yellow column appears in the butyrometer","Fat % = ………."]
t['principle']="Depends on centrifugal force: if 2 liquids, or one liquid of 2 portions, are swung together in the same tube, the heavier one goes far away from the revolving centre and the lighter one (fat) goes toward it."
t['notes']=["If separation of fat is not complete, put the tube in a hot water bath at 75 °C, then centrifuge again.","Judgement wording in the second sheet: legal fat % of this species, then my sample, then partial skimming or normal."]
# ---- snf
t=TB['snf']
t['procedure']=["Get the C.L.R. by lactometer (with temperature correction)","Get the fat % by the Gerber method","Total solids % = Fat % × 1.2 + C.L.R./4 + 0.14 (cow) or 0.25 (buffalo)","SNF % = Total solids % − Fat %"]
t['notes']=["The question can give different data. C.L.R. unknown, fat given: get C.L.R. by the lactometer steps, then use the formula.","Fat unknown, C.L.R. given: do the Gerber test, write it out, then use the formula.","Both given: substitute directly. Both unknown: get C.L.R. by lactometer and fat by Gerber (write the steps), then use the formula.","For each exam answer: Principle, Procedure (with drawing), Result, Judgement, Significance."]
# ---- formalin
t=TB['for']; t['sub']="Hehner's test · chemical preservative"
t['procedure']=["5 ml milk + 5 ml distilled water (dilution), mix","Add 2 drops of FeCl₃ (yellow), mix","Add a few amounts of Gerber H₂SO₄ down the tube wall and do NOT mix (it is heavy and sinks under the milk)","Look for the ring between the two layers"]
t['notes']=["Exact quantities may not be given in the exam: write them as memorised.","Write only the result you got, not both."]
t['result']=["Two layers form with a ring between them:"]+t['result']
for k,txt in (('sal','Write only the result you got, not both.'),('bor','Write only the result you got, not both.'),('h2o','Write only the result you got, not both.')):
    TB[k]['notes']=[txt]
TB['sal']['procedure'][1]="Add 2 drops of FeCl₃ solution (yellow)"
t=TB['bor']; t['extra_prin']="The glycerin-water mixture combines with boric acid and raises the acidity, so phenolphthalein turns from pink to colourless (positive)."
TB['h2o']['procedure'][4]="Add a few drops (about 0.5 ml) of 0.5% hot potato starch"
TB['h2o']['sub']="Pen's test modified by Rushdy"
# ---- titratable acidity
t=TB['tit']
t['notes']=["Second sheet gives the standard method with NaOH N/9: 10 ml milk + 20 ml distilled water (free from CO₂) + 1 ml of 1% phenolphthalein, titrate drop by drop with mixing to a persistent faint pink (strawberry-yoghurt colour). The first sheet says N/10 NaOH.",
 "1 ml NaOH = 0.01 L.A, so acidity % = R/10 × 100 × 0.01 = R/10 % L.A. Acidity degree = R/10 × 100 = R × 10 (second sheet).",
 "The pink can fade after a while because CO₂ from the air acidifies the milk. As soon as the colour stays steady with continued mixing, take the reading.",
 "If the acidity is more than legal: soured, bad quality, unfit for human consumption and heat treatment. If it is not: normal. Write the judgement on 3 lines."]
t['sig_extra']=["Raised acidity makes the milk unfit for human consumption.","Unfit for heat treatment."]
t['principle2']=None
# ---- APT / COB
t=TB['apt']; t['sig_extra']=["Raised acidity makes the milk unfit for human consumption.","Unfit for heat treatment."]
t['sub']="Sanitary & keeping quality · extra experiment"
t=TB['cob']; t['sig_extra']=["Raised acidity makes the milk unfit for human consumption.","Unfit for heat treatment."]
t['procedure']=["5 ml milk in a test tube","Boil in a water bath for 5 minutes"]
t['sub']="Sanitary & keeping quality · extra experiment"
def page(title, body, depth=0, header=None):
    r='../'*depth
    hd = header or '<a class="brand" href="%sindex.html"><span class="mark">M</span><span>Milk Hygiene</span></a>'%r
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="theme-color" content="#0a1020"><link rel="stylesheet" href="{r}style.css"></head><body>
<header class="top"><div class="wrap topin">{hd}<nav><a href="{r}index.html">Tests</a><a href="{r}exam.html">Exam</a></nav></div></header>
{body}
<footer class="wrap foot">Built from the Milk Hygiene practical sheet (Dr. Vet). Animations are illustrative reconstructions of the written steps; narration is the recorded Arabic explanation.</footer></body></html>'''
# home
cards=''.join(f'''<a class="tcard" href="test/{t['key']}.html"><div class="th"><img loading="lazy" src="poster/{t['key']}.jpg" alt=""><span class="tn">{t['num']:02d}</span></div><div class="tb"><h2>{e(t['name'])}</h2><p>{e(t.get('sub',''))}</p><span class="go">Watch &amp; revise <i>&rarr;</i></span></div></a>''' for t in T)
home=f'''<section class="hero"><div class="wrap"><div class="eyebrow">Practical revision</div><h1>Milk hygiene<br><em>practical tests</em></h1><p class="lede">Ten lab tests from the practical sheet. Each has an animated walkthrough, then the use, procedure, result and judgement.</p><div class="cta"><a class="btn" href="test/lac.html">Start with test 1</a><a class="btn ghost" href="exam.html">Exam questions</a></div></div></section>
<main class="wrap"><div class="sect"><h3>All tests</h3><span>{len(T)} animations</span></div><div class="grid">{cards}</div></main>'''
os.makedirs('test',exist_ok=True)
open('index.html','w').write(page('Milk hygiene — practical tests',home))
def blk(h,inner,cls=''): return f'<section class="blk {cls}"><h3>{h}</h3>{inner}</section>'
for i,t in enumerate(T):
    k=t['key']
    PR={'lac':['Determination of specific gravity of milk.','Detect adulteration by addition of water.','Detect adulteration by removal of fat (partial skimming).'],
     'ger':['Depends on centrifugal force: when a liquid of two portions is swung together in the same tube,','the heavier portion goes far away from the revolving centre,','the lighter portion (fat) goes toward the revolving centre.'],
     'snf':['Determination of S.N.F of the given milk sample.'],
     'tit':['Determination of titratable acidity by the standard method.'],
     'apt':['Determination of acid % in a milk sample, and the sanitary and keeping quality of milk.'],
     'cob':['Determination of acid % in a milk sample, and the sanitary and keeping quality of milk.']}
    CH=['Poisonous and carcinogenic.','Interfere with the normal process of digestion.','Interfere with the ripening process of milk, producing products of inferior quality.','Promote carelessness and uncleanliness.']
    SG={'lac':['As the principle: specific gravity of milk, and detection of adulteration by water or by removal of fat.'],
     'ger':['Determining fat % in a milk sample.','Detecting adulteration by partial skimming.'],
     'snf':['Determination of S.N.F of the given milk sample.','Detection of adulteration of milk by addition of water and/or partial skimming.'],
     'for':CH,'sal':CH,'bor':CH,'h2o':CH,
     'tit':['Sanitary and keeping quality test.','Determine the titratable acidity of milk.'],
     'apt':['Sanitary and keeping quality test.','Acidity of milk reaches 0.21% lactic acid in: mastitic milk caused by S. agalactiae, colostrum, sweet curdling.'],
     'cob':['Sanitary and keeping quality test.','Detect if milk acidity reaches 0.23% lactic acid.']}
    pr=PR.get(k,[t['use']])
    if k=='ger': pr=[t['principle']]
    if t.get('extra_prin'): pr=pr+[t['extra_prin']]
    US={'lac':'Find the specific gravity of milk and spot added water or removed fat.','ger':'Measure the fat % of milk.','snf':'Find the SNF % and spot added water and/or partial skimming.',
     'for':'Check whether milk has formalin added as a preservative.','sal':'Check whether milk has salicylic acid added as a preservative.','bor':'Check whether milk has boric acid (borax) added as a preservative.','h2o':'Check whether milk has hydrogen peroxide added as a preservative.',
     'tit':'Measure how sour the milk is (titratable acidity) to judge its keeping quality.','apt':'Quick check of acidity: has the milk reached 0.21% lactic acid?','cob':'Quick check of acidity: has the milk reached 0.23% lactic acid?'}
    b=blk('Use',f'<p>{e(US[k])}</p>')
    b+=blk('Principle','<ul>'+''.join(f'<li>{e(x)}</li>' for x in pr)+'</ul>')
    if t.get('procedure'): b+=blk('Procedure','<ol>'+''.join(f'<li>{e(x)}</li>' for x in t['procedure'])+'</ol>')
    if t.get('result'): b+=blk('Result','<ul>'+''.join(f'<li>{e(x)}</li>' for x in t['result'])+'</ul>')
    if k=='snf':
        for ex in t['examples']:
            b+=blk('Worked example: '+e(ex['title']),'<ol>'+''.join(f'<li>{e(l)}</li>' for l in ex['lines'])+'</ol>','wide')
        j=''.join('<div class="br"><p class="l1">'+e(ex['title'].split(' — ')[0])+'</p>'+''.join(f'<p class="{"fin" if n==len(ex["judge"])-1 else ""}">{e(l)}</p>' for n,l in enumerate(ex['judge']))+'</div>' for ex in t['examples'])
        b+=blk('Judgement',j,'wide')
    elif t.get('judge'):
        j=''
        for br in t['judge']:
            j+='<div class="br">'+''.join(f'<p class="{"l1" if kk==0 else ("fin" if kk==len(br)-1 else "")}">{e(l)}</p>' for kk,l in enumerate(br))+'</div>'
        b+=blk('Judgement',j,'wide')
    b+=blk('Significance','<ul>'+''.join(f'<li>{e(x)}</li>' for x in SG[k]+t.get('sig_extra',[]))+'</ul>','wide')
    if t.get('notes'): b+=blk('Notes','<ul>'+''.join(f'<li>{e(x)}</li>' for x in t['notes'])+'</ul>','wide')
    if t.get('table'): b+=blk('Normal values (second sheet, p.12)','<div class="tw"><table><tr><th></th><th>Cow</th><th>Buffalo</th><th>Sheep</th><th>Goat</th><th>Camel</th></tr><tr><td>Sp. gr.</td><td>1.032</td><td>1.034</td><td>1.039</td><td>1.028</td><td>1.030</td></tr><tr><td>Fat %</td><td>3</td><td>5.5</td><td>4</td><td>2.5</td><td>-</td></tr><tr><td>T.S %</td><td>8.5</td><td>8.75</td><td>9</td><td>7.5</td><td>-</td></tr></table></div><p style="margin-top:10px">Sp. gr. of water = 1 at 4 °C. Milk is more than 1. Milk serum = 1.026. A dash means the sheet leaves it blank.</p>','wide')
    for ex in ([] if k=='snf' else t.get('examples',[])):
        b+=blk('Worked example: '+e(ex['title']),'<ol>'+''.join(f'<li>{e(l)}</li>' for l in ex['lines'])+'</ol>'+''.join(f'<p class="fin">{e(l)}</p>' for l in ex['judge']),'wide')
    if k=='lac' and t.get('note'): b+=f'<p class="note">{e(t["note"])}</p>'
    pv=T[i-1] if i>0 else None; nx=T[i+1] if i<len(T)-1 else None
    nav='<div class="pn">'+(f'<a href="{pv["key"]}.html"><small>&larr; Previous</small><b>{e(pv["name"])}</b></a>' if pv else '<span></span>')+(f'<a class="r" href="{nx["key"]}.html"><small>Next &rarr;</small><b>{e(nx["name"])}</b></a>' if nx else '<a class="r" href="../exam.html"><small>Next &rarr;</small><b>Exam questions</b></a>')+'</div><p class="back"><a href="../index.html">&#8962; Back to all tests</a></p>'
    body=f'''<main class="wrap tp"><div class="eyebrow">Test {t['num']} of {len(T)}</div><h1 class="th1">{e(t['name'])}</h1><p class="sub">{e(t.get('sub',''))}</p>
<div class="player"><video controls playsinline preload="metadata" poster="../poster/{t['key']}.jpg" src="../video/{t['key']}.mp4?v=2"></video><button class="fsb" onclick="var v=this.previousElementSibling;(v.requestFullscreen||v.webkitEnterFullscreen).call(v)">Fullscreen</button></div>
<div class="blks">{b}</div>{nav}</main>'''
    hdr=f'<a class="brand" href="../index.html"><span class="mark">M</span></a><div class="crumb"><small>Test {t["num"]}</small><b>{e(t["name"])}</b></div>'
    open(f'test/{t["key"]}.html','w').write(page(t['name']+' — Milk hygiene',body,1,hdr))
q=''.join(f'<article class="blk q"><h3>Question {i+1}</h3><h2>{e(x["q"])}</h2><ol>'+''.join(f'<li>{e(s)}</li>' for s in x['a'])+'</ol></article>' for i,x in enumerate(E))
ex=f'<main class="wrap tp"><div class="eyebrow">Practice</div><h1 class="th1">Exam questions</h1><p class="sub">"Detect in the given milk sample", with model answers in exam wording.</p>'+(f'<p class="note">{e(N)}</p>' if N else '')+f'<div class="blks one">{q}</div><p class="back"><a href="index.html">&#8962; Back to all tests</a></p></main>'
open('exam.html','w').write(page('Exam questions — Milk hygiene',ex))
