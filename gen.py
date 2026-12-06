import json, html, os
D=json.load(open('data.json')); T=D['T']; E=D['E']; N=D['N']
e=html.escape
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
    b+=blk('Significance','<ul>'+''.join(f'<li>{e(x)}</li>' for x in SG[k])+'</ul>','wide')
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
