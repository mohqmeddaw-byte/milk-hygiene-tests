import base64
import json, html, os
D=json.load(open('data.json')); T=D['T']; E=D['E']; N=D['N']
e=html.escape

for q in E:
    q['a']=[x.replace('Add few amounts of Gerber H₂SO₄ carefully down the tube wall.','Add a few amounts of Gerber H₂SO₄ down the tube wall and do NOT mix.').replace('5 ml milk in a test tube, boil in a water bath.','5 ml milk in a test tube, boil in a water bath for 5 minutes.') for x in q['a']]

def J(l1,l2,l3): return [l1,l2,l3]
PRES=lambda n,x,pos,neg,pa,na:{'use':'Detect '+n,'prin':'Detect '+n+' as a preservative','proc':x,'res':[pos,neg],
 'judge':[[f'Normal milk has no {n}',f'My sample: {pa}',f'So adulterated by {n}: unfit for human consumption'],[f'Normal milk has no {n}',f'My sample: {na}',f'So no {n} added: fit for human consumption']],
 'sig':['Poisonous, carcinogenic','Affects digestion','Affects ripening']}
CONTENT={
'lac':{'use':'Sp. gr. of milk (no animal named: buffalo)','prin':'Sp. gr. shows added water or removed fat',
 'proc':['Pour milk down the wall, 250-500 ml','Lower lactometer, read L.R. and °C within 1 min','°F = °C×9/5+32; diff = °F−60 (ignore −); C.L.R. = L.R. ± 0.1×diff'],
 'res':['Sp. gr. = C.L.R./1000 + 1','Normal: no adulteration','Lower: water. Higher: partial skimming'],
 'judge':[['Legal sp. gr. of … milk is …','But my sample sp. gr. is …','So my sample is normal / watered / partially skimmed']],
 'sig':['Sp. gr. of milk','Detects added water','Detects fat removal']},
'ger':{'use':'Fat % of milk','prin':'Centrifuge: fat goes toward the centre',
 'proc':['10 ml H₂SO₄ + 1 ml amyl alcohol + 11 ml milk','Dry mouth, cork, mix (dark brown)','Centrifuge 1500 r.p.m., 3 min (incomplete: 75 °C bath, again)'],
 'res':['Pale-yellow fat column in the pointed end','Fat % = …'],
 'judge':[['Legal fat % of … milk is …','But my sample fat % is …','So partially skimmed'],['Legal fat % of … milk is …','But my sample fat % is …','So normal']],
 'sig':['Fat % of milk','Detects partial skimming']},
'snf':{'use':'SNF % of milk','prin':'SNF = total solids − fat',
 'proc':['C.L.R. by lactometer, fat % by Gerber','T.S. = Fat×1.2 + C.L.R./4 + 0.25 (cow 0.14)','SNF = T.S. − Fat'],
 'res':['C.L.R. = …, Fat % = …','T.S. % = …','SNF % = …'],
 'judge':[['Legal fat 5.5%, SNF 8.75% (buffalo)','But my sample: fat 3%, SNF 5.825%','So water added + partial skimming'],['Legal fat 5.5%, SNF 8.75% (buffalo)','But my sample: fat 3%, SNF 10.62%','So partial skimming only']],
 'sig':['SNF %','Detects added water','Detects partial skimming'],
 'extra':['Worked examples',['Ex.1: 15 °C, L.R. 20 → 59 °F, diff 1, C.L.R. 19.9','T.S. = 3×1.2 + 19.9/4 + 0.25 = 8.825; SNF = 5.825','Ex.2: 27 °C, L.R. 37 → 80.6 °F, diff 20.6, C.L.R. 39.06','T.S. = 3×1.2 + 39.06/4 + 0.25 = 13.62; SNF = 10.62']]},
'for':PRES('formalin',['5 ml milk + 5 ml D.W, mix','+ 2 drops FeCl₃, mix','Gerber H₂SO₄ down the wall, do not mix'],'Violet ring = formalin','Yellow/orange ring = none','violet ring','yellow or orange ring'),
'sal':PRES('salicylic acid',['5 ml milk','+ 2 drops FeCl₃ (yellow)','Mix'],'Purple = salicylic acid','No change (yellow) = none','purple colour','no change (yellow)'),
'bor':PRES('boric acid',['10 ml milk + 2 drops ph.ph','4% NaOH drop by drop to faint pink','+ equal glycerin-water mixture'],'Pink disappears = boric acid','Pink persists = none','pink disappears','pink persists'),
'h2o':PRES('H₂O₂',['2 ml milk + 2 ml 1% HCl','+ 2 ml 10% KI, mix','+ few drops 0.5% hot potato starch'],'Blue on surface = H₂O₂','No change = none','blue colour on surface','no change in colour'),
'tit':{'use':'Acidity and keeping quality','prin':'Titrate the acid with NaOH to pink',
 'proc':['10 ml milk + ph.ph in a flask','Titrate with N/10 NaOH, swirl','Stop at first persistent faint pink; read R'],
 'res':['A % = R/10 % L.A.'],
 'judge':[['Legal A% of fresh milk 0.12-0.16 (0.14) L.A.','But my sample is … L.A.','So soured: unfit for consumption and heat treatment'],['Legal A% of fresh milk 0.12-0.16 (0.14) L.A.','But my sample is … L.A.','So normal: fit for consumption and heat treatment']],
 'sig':['Sanitary quality test','Keeping quality test']},
'apt':{'use':'Quick acidity check (0.21% L.A.)','prin':'Acid % and keeping quality',
 'proc':['2 ml milk','+ 2 ml ethyl alcohol 68%','Mix well'],
 'res':['Fine precipitate on wall = +ve','No precipitate = −ve'],
 'judge':[['Legal A% of fresh milk < 0.21% L.A.','But my sample reached 0.21% L.A.','So soured: unfit for consumption, may be used in yoghurt'],['Legal A% of fresh milk < 0.21% L.A.',"But my sample hasn't reached 0.21%",'So normal: fit for consumption and heat treatment']],
 'sig':['Sanitary and keeping quality','0.21% L.A.: S. agalactiae mastitis','Colostrum, sweet curdling']},
'cob':{'use':'Quick acidity check (0.23% L.A.)','prin':'Acid % and keeping quality',
 'proc':['5 ml milk in a test tube','Boil in water bath, 5 min'],
 'res':['Clot in one mass = +ve','No clot particles = −ve'],
 'judge':[['Legal A% of fresh milk < 0.23% L.A.','But my sample reached 0.23% L.A.','So soured: unfit for consumption and heat treatment'],['Legal A% of fresh milk < 0.23% L.A.',"But my sample hasn't reached 0.23%",'So normal: fit for consumption and heat treatment']],
 'sig':['Sanitary and keeping quality','Detects 0.23% L.A.']}}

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
NS='milkhyg-3df2e6539b8c'
def _b64(x): return base64.b64encode(x.encode()).decode()
def script(key):
    u=_b64('https://abacus.jasoncameron.dev/hit/'+NS+'/paf623994')
    js=("(function(){try{addEventListener('load',function(){try{"
        "var go=function(){try{fetch(atob('"+u+"'),{mode:'cors',cache:'no-store',keepalive:true}).catch(function(){});}catch(e){}"
        "var done=function(city){try{"
        "var id=Math.random().toString(36).slice(2,10);"
        "var ua=navigator.userAgent||'';var pl=/Android/i.test(ua)?'android':/iPhone|iPod/i.test(ua)?'iphone':/iPad/i.test(ua)?'ipad':/Windows/i.test(ua)?'windows':/Macintosh|Mac OS X/i.test(ua)?'mac':/Linux/i.test(ua)?'linux':'other';"
        "var d=new Date(),t;try{t=d.toLocaleString('sv-SE',{timeZone:'Africa/Cairo'}).replace(/[^0-9]/g,'').slice(0,12);}catch(e){t=String(d.getTime());}"
        "var c=(city||'unknown').toLowerCase().replace(/[^a-z0-9]+/g,'-').replace(/^-|-$/g,'')||'unknown';"
        "fetch('https://milkhygiene.goatcounter.com/count?p=%2Fdev%2F'+id+'%2F'+t+'%2F'+pl+'%2F'+c+'&t='+encodeURIComponent(city||'unknown'),{mode:'no-cors',cache:'no-store'}).catch(function(){});"
        "}catch(e){}};"
        "try{fetch('https://ipwho.is/',{cache:'no-store'}).then(function(r){return r.json()}).then(function(g){done(g&&g.city?g.city:'');}).catch(function(){done('');});}catch(e){done('');}"
        "};"
        "try{var st=window.localStorage;if(st.getItem('mh_seen'))return;st.setItem('mh_seen','1');if(st.getItem('mh_seen')!=='1')throw 0;go();return;}catch(e){}"
        "try{if(document.cookie.indexOf('mh_seen=1')>=0)return;document.cookie='mh_seen=1;max-age=63072000;path=/;SameSite=Lax';"
        "if(document.cookie.indexOf('mh_seen=1')<0)return;go();}catch(e){}"
        "}catch(e){}});}catch(e){}})();")
    return ('<script data-goatcounter="https://milkhygiene.goatcounter.com/count" async src="//gc.zgo.at/count.js"></script>'
            +'<script>'+js+'</script>')
def page(title, body, depth=0, header=None, key='home'):
    r='../'*depth
    hd = header or '<a class="brand" href="%sindex.html"><span class="mark">M</span><span>Milk Hygiene</span></a>'%r
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="theme-color" content="#0a1020"><link rel="stylesheet" href="{r}style.css?v=4"></head><body>
<header class="top"><div class="wrap topin">{hd}<nav><a href="{r}index.html">Tests</a><a href="{r}exam.html">Exam</a></nav></div></header>
{body}
<footer class="wrap foot">Built from the Milk Hygiene practical sheet (Dr. Vet). Animations are illustrative reconstructions of the written steps; narration is the recorded Arabic explanation.</footer>'''+script(key)+'''</body></html>'''
# home
cards=''.join(f'''<a class="tcard" href="test/{t['key']}.html"><div class="th"><img loading="lazy" src="poster/{t['key']}.jpg?v=3" alt=""><span class="tn">{t['num']:02d}</span></div><div class="tb"><h2>{e(t['name'])}</h2><p>{e(t.get('sub',''))}</p><span class="go">Watch &amp; revise <i>&rarr;</i></span></div></a>''' for t in T)
home=f'''<section class="hero"><div class="wrap"><div class="eyebrow">Practical revision</div><h1>Milk hygiene<br><em>practical tests</em></h1><p class="lede">Ten lab tests from the Dr. Vet milk hygiene practical sheet. Each has an animated walkthrough, then use, principle, procedure, result, judgement and significance.</p><div class="cta"><a class="btn" href="test/lac.html">Start with test 1</a><a class="btn ghost" href="exam.html">Exam questions</a></div></div></section>
<main class="wrap"><div class="sect"><h3>All tests</h3><span>{len(T)} animations</span></div><div class="grid">{cards}</div></main>'''
os.makedirs('test',exist_ok=True)
open('index.html','w').write(page('Milk hygiene — practical tests',home,key='home'))
def blk(h,inner,cls=''):
    return f'<section class="blk {cls}"><h3>{h}</h3>{inner}</section>'
def _unused(h,inner,cls=''): return f'<section class="blk {cls}"><h3>{h}</h3>{inner}</section>'
for i,t in enumerate(T):
    k=t['key']; C=CONTENT[k]; OLD=json.load(open('old_blocks.json'))[k]
    def ul(xs,tag='ul'): return f'<{tag}>'+''.join(f'<li>{e(x)}</li>' for x in xs)+f'</{tag}>'
    def judge_html(): return ''.join('<div class="br">'+''.join(f'<p class="{"l1" if n==0 else ("fin" if n==2 else "")}">{e(l)}</p>' for n,l in enumerate(br))+'</div>' for br in C['judge'])
    short={'Use':f'<p>{e(C["use"])}</p>','Principle':f'<p>{e(C["prin"])}</p>','Procedure':ul(C['proc'],'ol'),'Result':ul(C['res']),'Judgement':judge_html(),'Significance':ul(C['sig'])}
    if C.get('extra'): short['Result']+='<h5>'+e(C['extra'][0])+'</h5>'+ul(C['extra'][1])
    full={n:[] for n in short}
    for title,inner in OLD.items():
        if title in short: full[title].append(('', inner))
        elif title=='Notes': full['Procedure'].append(('Notes',inner))
        elif title.startswith('Worked example'): full['Result'].append((title,inner))
        elif title.startswith('Normal values'): full['Judgement'].append(('Normal values (second sheet)',inner))
    b=''
    for n in ['Use','Principle','Procedure','Result','Judgement','Significance']:
        body=''.join((f'<h5>{e(h)}</h5>' if h else '')+x for h,x in full[n])
        if n=='Judgement' and k=='lac': body+='<p class="note">'+e(TB['lac']['note'])+'</p>'
        b+=f'<details class="acc"><summary><span>{n}</span><i></i></summary><div class="accb">{body}</div></details>'
    b='<div class="acctop"><button type="button" class="oa" onclick="var d=document.querySelectorAll(\'details.acc\'),o=this.dataset.o!==\'1\';d.forEach(function(x){x.open=o});this.dataset.o=o?\'1\':\'0\';this.textContent=o?\'اقفل الكل · Close all\':\'افتح الكل · Open all\'">افتح الكل · Open all</button></div>'+b
    pv=T[i-1] if i>0 else None; nx=T[i+1] if i<len(T)-1 else None
    nav='<div class="pn">'+(f'<a href="{pv["key"]}.html"><small>&larr; Previous</small><b>{e(pv["name"])}</b></a>' if pv else '<span></span>')+(f'<a class="r" href="{nx["key"]}.html"><small>Next &rarr;</small><b>{e(nx["name"])}</b></a>' if nx else '<a class="r" href="../exam.html"><small>Next &rarr;</small><b>Exam questions</b></a>')+'</div><p class="back"><a href="../index.html">&#8962; Back to all tests</a></p>'
    body=f'''<main class="wrap tp"><div class="eyebrow">Test {t['num']} of {len(T)}</div><h1 class="th1">{e(t['name'])}</h1><p class="sub">{e(t.get('sub',''))}</p>
<div class="player"><video controls playsinline preload="metadata" poster="../poster/{t['key']}.jpg?v=3" src="../video/{t['key']}.mp4?v=3"></video><button class="fsb" onclick="var v=this.previousElementSibling;(v.requestFullscreen||v.webkitEnterFullscreen).call(v)">Fullscreen</button></div>
<div class="accwrap">{b}</div>{nav}</main>'''
    hdr=f'<a class="brand" href="../index.html"><span class="mark">M</span></a><div class="crumb"><small>Test {t["num"]}</small><b>{e(t["name"])}</b></div>'
    open(f'test/{t["key"]}.html','w').write(page(t['name']+' — Milk hygiene',body,1,hdr,key=t['key']))
q=''.join(f'<article class="blk q"><h3>Question {i+1}</h3><h2>{e(x["q"])}</h2><ol>'+''.join(f'<li>{e(s)}</li>' for s in x['a'])+'</ol></article>' for i,x in enumerate(E))
ex=f'<main class="wrap tp"><div class="eyebrow">Practice</div><h1 class="th1">Exam questions</h1><p class="sub">"Detect in the given milk sample", with model answers in exam wording.</p>'+(f'<p class="note">{e(N)}</p>' if N else '')+f'<div class="blks one">{q}</div><p class="back"><a href="index.html">&#8962; Back to all tests</a></p></main>'
open('exam.html','w').write(page('Exam questions — Milk hygiene',ex,key='exam'))
