(function(){
  var T = TESTS, E = EXAM;
  function el(tag, cls, html){var n=document.createElement(tag); if(cls)n.className=cls; if(html!=null)n.innerHTML=html; return n;}
  var root = document.getElementById('tests');
  T.forEach(function(t){
    var c = el('article','card'); c.id = 'test-'+t.key;
    var head = el('div','chead');
    head.appendChild(el('div','num', String(t.num)));
    var h = el('div',''); h.appendChild(el('h2',null,t.name));
    if(t.sub) h.appendChild(el('p','sub',t.sub));
    head.appendChild(h); c.appendChild(head);
    var vw = el('div','vwrap');
    var v = document.createElement('video');
    v.controls = true; v.playsInline = true; v.preload = 'metadata';
    v.setAttribute('playsinline',''); v.setAttribute('webkit-playsinline','');
    v.src = 'video/'+t.key+'.mp4';
    v.poster = 'poster/'+t.key+'.jpg';
    vw.appendChild(v);
    var fs = el('button','fs','Fullscreen');
    fs.addEventListener('click', function(){
      if(v.requestFullscreen) v.requestFullscreen();
      else if(v.webkitEnterFullscreen) v.webkitEnterFullscreen();
      else if(vw.requestFullscreen) vw.requestFullscreen();
    });
    vw.appendChild(fs); c.appendChild(vw);
    var b = el('div','blocks');
    b.appendChild(el('div','b', '<h3>Use</h3><p>'+t.use+'</p>'));
    if(t.procedure && t.procedure.length){
      b.appendChild(el('div','b', '<h3>Procedure</h3><ol>'+t.procedure.map(function(s){return '<li>'+s+'</li>';}).join('')+'</ol>'));
    }
    if(t.result && t.result.length){
      b.appendChild(el('div','b', '<h3>Result</h3><ul>'+t.result.map(function(s){return '<li>'+s+'</li>';}).join('')+'</ul>'));
    }
    if(t.judge && t.judge.length){
      var jh = '<h3>Judgement</h3>';
      t.judge.forEach(function(br){
        jh += '<div class="branch">';
        br.forEach(function(line,i){
          var cls = i===0 ? 'first' : (i===br.length-1 ? 'fin' : '');
          jh += '<p class="'+cls+'">'+line+'</p>';
        });
        jh += '</div>';
      });
      b.appendChild(el('div','b judge span2', jh));
    }
    if(t.principle) b.appendChild(el('div','b span2','<h3>Principle</h3><p>'+t.principle+'</p>'));
    if(t.examples && t.examples.length){
      t.examples.forEach(function(ex){
        var hh = '<h3>'+ex.title+'</h3><ol>'+ex.lines.map(function(l){return '<li>'+l+'</li>';}).join('')+'</ol>';
        hh += '<div style="margin-top:8px">'+ex.judge.map(function(l){return '<p class="fin" style="margin:4px 0">'+l+'</p>';}).join('')+'</div>';
        b.appendChild(el('div','b span2', hh));
      });
    }
    c.appendChild(b);
    if(t.note) c.appendChild(el('div','note', t.note));
    root.appendChild(c);
  });
  var ex = document.getElementById('exam');
  if(typeof EXAM_NOTE !== 'undefined' && EXAM_NOTE) ex.appendChild(el('div','examnote', EXAM_NOTE));
  E.forEach(function(q,i){
    var d = el('article','q');
    d.appendChild(el('div','qn','Question '+(i+1)));
    d.appendChild(el('h2',null,q.q));
    d.appendChild(el('ol', null, q.a.map(function(s){return '<li>'+s+'</li>';}).join('')));
    ex.appendChild(d);
  });
  var btns = document.querySelectorAll('.seg-btn');
  btns.forEach(function(btn){
    btn.addEventListener('click', function(){
      btns.forEach(function(o){o.classList.remove('is-on');});
      btn.classList.add('is-on');
      var on = btn.dataset.tab;
      document.getElementById('tests').hidden = on !== 'tests';
      document.getElementById('exam').hidden = on !== 'exam';
      document.getElementById('hint').textContent = on === 'tests' ? 'Tap a card to play its animation' : 'Model answers, in exam wording';
      window.scrollTo({top: document.querySelector('.bar').offsetTop - 1, behavior:'smooth'});
    });
  });
})();
