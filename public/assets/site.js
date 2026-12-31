/* Valor.G v1 — menu, índice de serviços, formulários (validação e pré-visualização sem envio). */
(function () {
  'use strict';
  // Menu do telemóvel
  var abrir = document.querySelector('.top .menu-btn');
  var folha = document.getElementById('folha');
  if (abrir && folha) {
    var fechar = folha.querySelector('.fechar');
    function abre() { folha.hidden = false; abrir.setAttribute('aria-expanded', 'true'); document.body.style.overflow = 'hidden'; fechar.focus(); }
    function fecha() { folha.hidden = true; abrir.setAttribute('aria-expanded', 'false'); document.body.style.overflow = ''; abrir.focus(); }
    abrir.addEventListener('click', abre);
    fechar.addEventListener('click', fecha);
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !folha.hidden) fecha(); });
    // fecha se o ecrã passar a largura de computador com o menu aberto
    var mq = window.matchMedia ? window.matchMedia('(min-width:961px)') : null;
    if (mq && mq.addEventListener) mq.addEventListener('change', function (m) { if (m.matches && !folha.hidden) fecha(); });
  }

  // Índice de serviços: marca o serviço escolhido ou o que está à vista.
  // Os cartões ficam dois a dois na mesma linha, por isso na mesma altura escolhe-se o da esquerda,
  // excepto se for o que se acabou de escolher no índice.
  var indice = document.querySelector('.indice');
  if (indice) {
    var links = Array.prototype.slice.call(indice.querySelectorAll('a'));
    var alvos = links.map(function (a) { return document.getElementById(a.getAttribute('href').slice(1)); });
    var escolhido = location.hash ? location.hash.slice(1) : '';
    function marca(id) { links.forEach(function (a) { a.classList.toggle('on', a.getAttribute('href') === '#' + id); }); }
    function actualiza() {
      var linha = window.innerHeight * 0.35, melhor = null, topo = -Infinity;
      alvos.forEach(function (el) {
        if (!el) return;
        var t = Math.round(el.getBoundingClientRect().top);
        if (t <= linha && t > topo) { topo = t; melhor = el; }
        else if (t <= linha && t === topo && el.id === escolhido) { melhor = el; }
      });
      if (melhor) marca(melhor.id); else if (alvos[0]) marca(alvos[0].id);
    }
    links.forEach(function (a) { a.addEventListener('click', function () { escolhido = a.getAttribute('href').slice(1); marca(escolhido); }); });
    var pend = false;
    window.addEventListener('scroll', function () { if (!pend) { pend = true; requestAnimationFrame(function () { pend = false; actualiza(); }); } }, { passive: true });
    window.addEventListener('hashchange', function () { escolhido = location.hash.slice(1); actualiza(); });
    actualiza();
  }
  // Âncora de serviço no telemóvel abre o item do acordeão
  var mh = location.hash && document.getElementById('m-' + location.hash.slice(1));
  if (mh && mh.tagName === 'DETAILS' && window.matchMedia('(max-width:960px)').matches) { mh.open = true; mh.scrollIntoView(); }
  else if (mh && window.matchMedia('(max-width:960px)').matches) { mh.scrollIntoView(); }

  // Formulários
  var MSG = {
    nome: 'Escreva o seu nome',
    email: 'Escreva o email no formato nome@exemplo.com',
    telefone: 'Escreva o telefone só com números, espaços e o sinal +',
    empresa: 'Escreva o nome da empresa',
    area: 'Escolha uma área de interesse',
    mensagem: 'Escreva a sua mensagem',
    areaprof: 'Escreva a sua área profissional',
    cv: 'Escolha o CV em PDF ou Word',
    cvTam: 'O CV tem mais de 5 MB. Escolha um ficheiro mais pequeno',
    cvTipo: 'O CV tem de ser PDF ou Word',
    autoriza: 'Para enviar, autorize o tratamento dos dados'
  };
  function valor(f, n) { var el = f.elements[n]; return el ? (el.value || '').trim() : ''; }
  function marca(f, id, msg) {
    var box = f.querySelector('#' + id + '-erro');
    var el = f.querySelector('#' + id);
    if (box) { box.hidden = !msg; box.querySelector('span').textContent = msg || ''; }
    if (el) { if (msg) el.setAttribute('aria-invalid', 'true'); else el.removeAttribute('aria-invalid'); }
    if (id === 'cv') f.querySelector('.anexo').classList.toggle('err', !!msg);
  }
  function valida(f) {
    var erros = [];
    var empresa = f.id === 'f-contacto' && (f.querySelector('input[name=quem]:checked') || {}).value === 'empresa';
    function req(id, cond, msg) { var bad = cond; marca(f, id, bad ? msg : ''); if (bad) erros.push([id, msg]); }
    req('nome', !valor(f, 'nome'), MSG.nome);
    req('email', !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(valor(f, 'email')), MSG.email);
    var tel = valor(f, 'telefone');
    req('telefone', tel && !/^\+?[0-9 ]{7,18}$/.test(tel), MSG.telefone);
    if (f.id === 'f-contacto') {
      if (empresa) req('empresa', !valor(f, 'empresa'), MSG.empresa); else marca(f, 'empresa', '');
      req('area', !valor(f, 'area'), MSG.area);
      req('mensagem', !valor(f, 'mensagem'), MSG.mensagem);
    } else {
      req('areaprof', !valor(f, 'areaprof'), MSG.areaprof);
      var fic = f.elements.cv.files[0];
      var msg = !fic ? MSG.cv : (fic.size > 5 * 1024 * 1024 ? MSG.cvTam : (!/\.(pdf|docx?)$/i.test(fic.name) ? MSG.cvTipo : ''));
      req('cv', !!msg, msg);
    }
    req('autoriza', !f.elements.autoriza.checked, MSG.autoriza);
    var resumo = f.querySelector('.resumo');
    if (erros.length) {
      resumo.querySelector('h2').textContent = erros.length === 1 ? 'Há 1 campo por corrigir' : 'Há ' + erros.length + ' campos por corrigir';
      var ul = resumo.querySelector('ul'); ul.innerHTML = '';
      erros.forEach(function (e) {
        var li = document.createElement('li'), a = document.createElement('a');
        a.href = '#' + e[0]; a.textContent = e[1];
        a.addEventListener('click', function (ev) { ev.preventDefault(); var t = f.querySelector('#' + e[0]); t.focus(); t.scrollIntoView({ block: 'center' }); });
        li.appendChild(a); ul.appendChild(li);
      });
      resumo.hidden = false; resumo.focus();
    } else resumo.hidden = true;
    return !erros.length;
  }
  document.querySelectorAll('form[novalidate]').forEach(function (f) {
    // Área vinda da página Serviços
    var area = new URLSearchParams(location.search).get('area');
    if (area && f.elements.area) { f.elements.area.value = area; }
    var qp = new URLSearchParams(location.search), qv = (/^(empresa|particular)$/.test(qp.get('quem') || '') ? qp.get('quem') : '') || (/^(carreira|curriculo|entrevistas)$/.test(area || '') ? 'particular' : '');
    if (qv) { var r = f.querySelector('input[name=quem][value=' + qv + ']'); if (r) r.checked = true; }
    // Empresa só para empresas
    var radios = f.querySelectorAll('input[name=quem]');
    function quem() {
      var v = (f.querySelector('input[name=quem]:checked') || {}).value;
      var b = f.querySelector('#bloco-empresa'); if (b) b.hidden = v !== 'empresa';
      var d = document.getElementById('dica-cand'); if (d) d.hidden = v !== 'particular';
    }
    radios.forEach(function (r) { r.addEventListener('change', quem); }); quem();
    // CV escolhido
    var cv = f.elements.cv;
    if (cv) cv.addEventListener('change', function () {
      var t = document.getElementById('cv-txt'), fic = cv.files[0];
      t.innerHTML = fic ? '<b></b>, ' + Math.max(1, Math.round(fic.size / 1024)) + ' KB' : '<b>Carregar CV</b> ou arraste o ficheiro para aqui';
      if (fic) t.querySelector('b').textContent = fic.name;
      f.querySelector('.anexo').classList.toggle('ok', !!fic);
    });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      if (f.elements.website && f.elements.website.value) return; // armadilha para robôs
      if (!valida(f)) return;
      var btn = f.querySelector('button[type=submit]'), txt = btn.textContent;
      btn.style.minWidth = btn.offsetWidth + 'px'; btn.textContent = 'A enviar…'; btn.setAttribute('aria-busy', 'true'); btn.disabled = true;
      // Pré-visualização: nada sai do navegador. Na versão final, envio para /api/*.php
      setTimeout(function () {
        var ok = document.getElementById(f.id === 'f-contacto' ? 'ok-contacto' : 'ok-cand');
        ok.querySelectorAll('[data-nome]').forEach(function (s) { s.textContent = valor(f, 'nome').split(' ')[0]; });
        ok.querySelectorAll('[data-email]').forEach(function (s) { s.textContent = valor(f, 'email'); });
        var fut = ok.querySelector('[data-futuro]'); if (fut) fut.hidden = !f.elements.futuro.checked;
        f.reset(); f.hidden = true; ok.hidden = false; ok.focus();
        btn.textContent = txt; btn.removeAttribute('aria-busy'); btn.disabled = false;
      }, 700);
    });
  });
})();
/* Árvores: a do Início cresce quando entra no ecrã; a brisa pára quando a árvore sai do ecrã (poupa bateria). */
(function () {
  document.documentElement.classList.add('js');
  var as = document.querySelectorAll('.vg-arvore, .hero .copa');
  if (!as.length) return;
  if (!('IntersectionObserver' in window)) { as.forEach(function (a) { a.classList.add('vivo'); }); return; }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      e.target.classList.toggle('parado', !e.isIntersecting);
      if (e.isIntersecting) e.target.classList.add('vivo');
    });
  }, { threshold: 0.25 });
  as.forEach(function (a) { io.observe(a); });
})();
/* v3.2: vento nas folhas (Início) e haste que cresce com a leitura (Sobre nós, A nossa história).
   Vento: cada folha roda a partir do pé com balanço lento, tremor leve e rajadas irregulares que passam da esquerda
   para a direita (camadas de ruído, como no GPU Gems 3, cap. 6). Máximo de uns 5 graus. O tronco não mexe.
   Movimento reduzido: tudo completo e parado. Sem JavaScript fica a brisa simples em CSS. */
(function () {
  'use strict';
  if (!('IntersectionObserver' in window) || !window.requestAnimationFrame) return;
  var mq = window.matchMedia('(prefers-reduced-motion: reduce)');
  var NS = 'http://www.w3.org/2000/svg';
  var R = []; (function () { var s = 7; for (var i = 0; i < 256; i++) { s = (s * 16807) % 2147483647; R.push(s / 2147483647); } })();
  function ruido(x) { var i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return R[i & 255] + (R[(i + 1) & 255] - R[i & 255]) * u; }
  function suave(a, b, x) { var t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); }
  function rajada(t) { return suave(.42, .88, ruido(t * .17 + 11)); }
  var folhas = [], t0 = performance.now(), aCorrer = false;
  function agora() { return (performance.now() - t0) / 1000; }
  function angulo(o, t) {
    var tt = t - o.x * .0035, g = rajada(tt), b = .35 + .65 * g;
    var a = o.amp * b * (2 * ruido(tt * .32 + o.fase) - 1)
          + o.amp * .85 * g * (.7 + .3 * ruido(tt * .6 + o.fase))
          + o.amp * .28 * (.3 + b) * Math.sin(tt * 6.283 * o.freq + o.fase) * (.55 + .45 * ruido(tt * 1.4 + o.fase));
    var lim = Math.min(5, o.amp * 1.9);
    return { a: lim * Math.tanh(a / lim), vira: 1 - .07 * g * Math.abs(2 * ruido(tt * .9 + o.fase * 2) - 1) };
  }
  function aplicar(o, r, esc) {
    if (o.attr) o.el.setAttribute('transform', 'rotate(' + r.a.toFixed(2) + ') scale(' + (esc * r.vira).toFixed(3) + ' ' + esc.toFixed(3) + ')');
    else o.el.style.transform = 'rotate(' + r.a.toFixed(2) + 'deg) scaleX(' + r.vira.toFixed(3) + ')';
  }
  function passo() {
    if (mq.matches) { folhas.forEach(function (o) { aplicar(o, { a: 0, vira: 1 }, 1); }); aCorrer = false; return; }
    var t = agora(), vivas = 0;
    folhas.forEach(function (o) {
      if (!o.visivel || !o.ligado) return; vivas++;
      var esc = o.cres == null ? 1 : o.cres, dt = t - o.inicio;
      if (dt < 0) { aplicar(o, { a: 0, vira: 1 }, esc); return; }
      var e = suave(0, 2.2, dt), r = angulo(o, t);
      r.a *= e; r.vira = 1 - (1 - r.vira) * e; aplicar(o, r, esc);
    });
    if (vivas) requestAnimationFrame(passo); else aCorrer = false;
  }
  function arrancar() { if (!aCorrer && !mq.matches) { aCorrer = true; requestAnimationFrame(passo); } }
  var vis = new IntersectionObserver(function (es) {
    es.forEach(function (e) { (e.target._folhas || []).forEach(function (o) { o.visivel = e.isIntersecting; }); });
    arrancar();
  }, { rootMargin: '80px' });

  // Árvore e folhas do herói: o vento entra depois de crescerem
  function comVento(el, sel, espera, amps, freqs) {
    var lista = [];
    el.classList.add('vento');
    el.querySelectorAll(sel).forEach(function (p, i) {
      var bb = p.getBBox ? p.getBBox() : { x: 0 };
      lista.push({ el: p, amp: amps[i % amps.length], freq: freqs[i % freqs.length], x: bb.x, fase: i * 17.3 + 5, ligado: false, visivel: false });
    });
    el._folhas = lista; folhas = folhas.concat(lista); vis.observe(el);
    var cresce = new IntersectionObserver(function (es) {
      if (!es[0].isIntersecting) return;
      var t = agora() + espera; lista.forEach(function (o) { o.inicio = t; o.ligado = true; });
      cresce.disconnect(); arrancar();
    }, { threshold: .25 });
    cresce.observe(el);
  }
  document.querySelectorAll('.vg-arvore').forEach(function (a) { comVento(a, '.balanca', 1.8, [2.6, 2.4, 2.4, 1.7, 1.7], [1.9, 2.3, 2.1, 2.6, 2.8]); });
  document.querySelectorAll('.hero .copa').forEach(function (c) { comVento(c, '.f', 1.4, [1.7, 2.4, 2.6, 2.4, 1.7], [2.6, 2.3, 1.9, 2.1, 2.8]); });

  // Haste de A nossa história: desce com a leitura; uma folha oficial por parágrafo.
  // v3.2.1: as posições contam a partir da própria haste (o navegador pode pô-la noutra linha da grelha).
  var grade = document.querySelector('.hist-h');
  if (!grade) return;
  var haste = grade.querySelector('.haste'), fio = haste.querySelector('.fio'), gF = haste.querySelector('.folhas'),
      titulo = grade.querySelector('h2'), hist = grade.querySelector('.historia'), pars = [].slice.call(hist.querySelectorAll('p'));
  var FOLHA = [['M69.54 30.74 C79.39 29.30 83.87 18.54 81.73 11.23 C74.22 12.50 66.51 21.25 69.54 30.74Z', '#C49A4C', 69.54, 30.74, 3],
               ['M76.18 38.11 C84.10 41.59 92.37 35.72 94.15 29.34 C88.03 26.82 78.32 29.72 76.18 38.11Z', '#6FB3AC', 76.18, 38.11, 2.2]];
  var compr = 0, feito = 0, lista = [];
  function montar() {
    var gr = haste.getBoundingClientRect(), pilha = getComputedStyle(grade).gridTemplateColumns.split(' ').length < 2;
    var h = hist.getBoundingClientRect(), x0, y0, ant, ys = [];
    if (pilha) { x0 = h.left - gr.left + 12; y0 = h.top - gr.top + 4; ant = y0 - 26; }
    else { var tr = titulo.getBoundingClientRect(); x0 = tr.left - gr.left + 6; y0 = tr.bottom - gr.top + 28; ant = y0 + 14; }
    pars.forEach(function (p) { var y = Math.max(p.getBoundingClientRect().top - gr.top + 18, ant + 44); ys.push(y); ant = y; });
    var d = 'M' + x0 + ' ' + y0, xa = x0, ya = y0, pts = [];
    ys.forEach(function (y, i) { var x = x0 + (i % 2 ? (pilha ? 6 : 18) : 0), m = (y - ya) / 2; d += ' C' + xa + ' ' + (ya + m) + ' ' + x + ' ' + (y - m) + ' ' + x + ' ' + y; pts.push([x, y]); xa = x; ya = y; });
    fio.setAttribute('d', d); compr = fio.getTotalLength(); fio.style.strokeDasharray = compr;
    var tmp = document.createElementNS(NS, 'path'), segs = d.split(' C'), lim = []; haste.appendChild(tmp);
    for (var i = 1; i < segs.length; i++) { tmp.setAttribute('d', segs.slice(0, i + 1).join(' C')); lim.push(tmp.getTotalLength()); }
    haste.removeChild(tmp);
    var antigas = lista; folhas = folhas.filter(function (o) { return antigas.indexOf(o) < 0; }); lista = []; gF.textContent = '';
    pts.forEach(function (p, i) {
      var f = FOLHA[i % 2], esc = pilha ? 1.35 : 1.9, velha = antigas[i];
      var g = document.createElementNS(NS, 'g'); g.setAttribute('transform', 'translate(' + p[0] + ' ' + p[1] + ') scale(' + esc + ')');
      var no = document.createElementNS(NS, 'circle'); no.setAttribute('class', 'no'); no.setAttribute('r', (2.2 / esc).toFixed(2)); g.appendChild(no);
      var mov = document.createElementNS(NS, 'g'), path = document.createElementNS(NS, 'path');
      path.setAttribute('d', f[0]); path.setAttribute('fill', f[1]); path.setAttribute('transform', 'translate(' + (-f[2]) + ' ' + (-f[3]) + ')');
      mov.appendChild(path); g.appendChild(mov); gF.appendChild(g);
      var o = { el: mov, attr: true, amp: f[4], freq: 2 + i * .27, x: p[0] + i * 40, fase: i * 23.1 + 3, cres: velha ? velha.cres : 0,
                ligado: velha ? velha.ligado : false, inicio: velha ? velha.inicio : 0, visivel: true, no: no, limiar: lim[i] };
      lista.push(o);
    });
    grade._folhas = lista; folhas = folhas.concat(lista); vis.observe(grade);
    desenhar();
  }
  function crescer(o) {
    if (o.ligado) return; o.ligado = true; o.inicio = agora() + .7;
    var ti = performance.now();
    (function anima() { var k = Math.min(1, (performance.now() - ti) / 700); o.cres = 1 - Math.pow(1 - k, 3);
      if (!aCorrer) aplicar(o, { a: 0, vira: 1 }, o.cres); if (k < 1) requestAnimationFrame(anima); })();
    arrancar();
  }
  function desenhar() {
    if (mq.matches) feito = 1;
    else { var r = grade.getBoundingClientRect(); feito = Math.max(feito, Math.min(1, Math.max(0, (window.innerHeight * .72 - r.top) / (r.height || 1) * 1.08))); }
    var l = feito * compr; fio.style.strokeDashoffset = (compr - l).toFixed(1);
    lista.forEach(function (o) {
      var sim = l >= o.limiar - 2; o.no.style.opacity = sim ? 1 : 0;
      if (sim && mq.matches) { o.cres = 1; o.ligado = true; aplicar(o, { a: 0, vira: 1 }, 1); }
      else if (sim) crescer(o);
      else if (!o.ligado) aplicar(o, { a: 0, vira: 1 }, 0);
    });
  }
  var pend = false;
  window.addEventListener('scroll', function () { if (!pend) { pend = true; requestAnimationFrame(function () { pend = false; desenhar(); }); } }, { passive: true });
  if ('ResizeObserver' in window) new ResizeObserver(function () { montar(); }).observe(grade);
  else { montar(); window.addEventListener('resize', montar); }
  if (mq.addEventListener) mq.addEventListener('change', function () { desenhar(); arrancar(); });
})();
/* v3.3: Modelos de colaboração. A haste cresce de passo em passo quando o cartão aparece; cada círculo e o seu nome
   aparecem quando a haste chega; entre os passos nasce uma folha oficial; o visto desenha-se no fim e o texto do cartão
   entra depois. As folhas ficam com o vento leve. As posições contam a partir do próprio SVG. */
(function () {
  'use strict';
  var sec = document.querySelector('.mods');
  if (!sec || !('IntersectionObserver' in window) || !window.requestAnimationFrame) return;
  var NS = 'http://www.w3.org/2000/svg', mq = window.matchMedia('(prefers-reduced-motion: reduce)');
  var F = { ouro: ['M69.54 30.74 C79.39 29.30 83.87 18.54 81.73 11.23 C74.22 12.50 66.51 21.25 69.54 30.74Z', '#C49A4C', 69.54, 30.74],
            agua: ['M76.18 38.11 C84.10 41.59 92.37 35.72 94.15 29.34 C88.03 26.82 78.32 29.72 76.18 38.11Z', '#6FB3AC', 76.18, 38.11] };
  var R = []; (function () { var s = 7; for (var i = 0; i < 256; i++) { s = (s * 16807) % 2147483647; R.push(s / 2147483647); } })();
  function ruido(x) { var i = Math.floor(x), f = x - i, u = f * f * (3 - 2 * f); return R[i & 255] + (R[(i + 1) & 255] - R[i & 255]) * u; }
  function suave(a, b, x) { var t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); }
  function sai(k) { k = Math.min(1, Math.max(0, k)); return 1 - Math.pow(1 - k, 3); }
  function vento(o, t) { var tt = t - o.x * .0035, g = suave(.42, .88, ruido(tt * .17 + 11)), b = .35 + .65 * g;
    var a = o.amp * b * (2 * ruido(tt * .32 + o.fase) - 1) + o.amp * .85 * g * (.7 + .3 * ruido(tt * .6 + o.fase))
          + o.amp * .28 * (.3 + b) * Math.sin(tt * 6.283 * o.freq + o.fase) * (.55 + .45 * ruido(tt * 1.4 + o.fase));
    var lim = Math.min(5, o.amp * 1.9); return lim * Math.tanh(a / lim); }
  function seg() { return performance.now() / 1000; }
  function el(n, a) { var e = document.createElementNS(NS, n); for (var k in a) e.setAttribute(k, a[k]); return e; }
  function pos(m, a, c) { m.setAttribute('transform', 'rotate(' + a.toFixed(2) + ') scale(' + c.toFixed(3) + ')'); }
  sec.classList.add('anim');
  var cartoes = [];
  function montar(card, t0) {
    if (card._ov) card._ov.parentNode.removeChild(card._ov);
    var svg = el('svg', { 'class': 'ov', 'aria-hidden': 'true', focusable: 'false' }); card.appendChild(svg); card._ov = svg;
    var o = svg.getBoundingClientRect(), tempo = card.querySelector('.tempo'), tr = tempo.getBoundingClientRect();
    var cont = tempo.classList.contains('t-cont'), cor = cont ? '#6FB3AC' : '#C49A4C';
    var bolas = [].slice.call(tempo.querySelectorAll('.bola'));
    var c = bolas.map(function (b) { var r = b.getBoundingClientRect(); return [r.left + r.width / 2 - o.left, r.top + r.height / 2 - o.top, r.width / 2]; });
    var y = c[0][1], fimX = cont ? tr.right - o.left - 10 : c[c.length - 1][0], pts = c.map(function (p) { return p[0]; });
    if (cont) pts.push(fimX);
    var d = 'M' + pts[0].toFixed(1) + ' ' + y.toFixed(1), cum = [0], i;
    for (i = 1; i < pts.length; i++) { var a = pts[i - 1], b = pts[i], dx = b - a, w = i % 2 ? 8 : -8;
      d += ' C' + (a + dx / 3).toFixed(1) + ' ' + (y - w).toFixed(1) + ' ' + (a + 2 * dx / 3).toFixed(1) + ' ' + (y + w).toFixed(1) + ' ' + b.toFixed(1) + ' ' + y.toFixed(1); }
    var fio = el('path', { 'class': 'fio', d: d, stroke: cor }); svg.appendChild(fio);
    var tmp = el('path', {}), partes = d.split(' C'); svg.appendChild(tmp);
    for (i = 1; i < partes.length; i++) { tmp.setAttribute('d', partes.slice(0, i + 1).join(' C')); cum.push(tmp.getTotalLength()); }
    svg.removeChild(tmp);
    var L = cum[cum.length - 1]; fio.style.strokeDasharray = L + ' ' + L; fio.style.strokeDashoffset = L;
    var seta = null;
    if (cont) { seta = el('path', { 'class': 'seta', stroke: cor, d: 'M' + (fimX - 8) + ' ' + (y - 8) + ' L' + fimX + ' ' + y + ' L' + (fimX - 8) + ' ' + (y + 8) }); seta.style.opacity = 0; svg.appendChild(seta); }
    var esc = c[0][2] < 22 ? .9 : 1.1, fs = [];
    for (i = 1; i < pts.length; i++) {
      var meio = (cum[i - 1] + cum[i]) / 2, p = fio.getPointAtLength(meio), f = i % 2 ? F.ouro : F.agua, cima = i % 2;
      var g = el('g', { transform: 'translate(' + p.x.toFixed(1) + ' ' + (p.y + (cima ? -2 : 2)).toFixed(1) + ') scale(' + esc + ' ' + (cima ? esc : -esc) + ')' }), m = el('g', { transform: 'scale(0)' });
      m.appendChild(el('path', { d: f[0], fill: f[1], transform: 'translate(' + (-f[2]) + ' ' + (-f[3]) + ')' })); g.appendChild(m); svg.appendChild(g);
      fs.push({ m: m, em: meio / L, amp: f[1] === '#C49A4C' ? 3 : 2.4, freq: 2 + i * .3, fase: i * 19.7 + 4, x: p.x, nasceu: 0 });
    }
    var e = { card: card, fio: fio, seta: seta, L: L, cum: cum, bolas: bolas, fs: fs, t0: t0, dur: cont ? 2.3 : 1.8, vis: false };
    card._est = e; return e;
  }
  function quadro(e, t) {
    var rm = mq.matches, k = rm ? 99 : (e.t0 == null ? 0 : (t - e.t0) / e.dur), dz = sai(k);
    e.fio.style.strokeDashoffset = (e.L * (1 - dz)).toFixed(1);
    if (e.seta) { var ks = suave(.85, 1, dz); e.seta.style.opacity = ks; e.seta.setAttribute('transform', 'translate(' + ((1 - ks) * -6 + (rm ? 0 : Math.sin(t * 1.6) * 1.5 * ks)).toFixed(2) + ' 0)'); }
    var prog = (e.t0 == null && !rm) ? -1 : dz;
    e.bolas.forEach(function (b, i) { b.classList.toggle('on', prog >= (e.cum[i] || 0) / e.L - .02); });
    e.card.classList.toggle('feito', prog >= .999);
    e.fs.forEach(function (f) {
      var c = prog < f.em ? 0 : sai((prog - f.em) * 6); if (rm) c = 1;
      if (c < 1) f.nasceu = 0; else if (!f.nasceu) f.nasceu = t;
      pos(f.m, (c >= 1 && !rm) ? vento(f, t) * suave(0, 1.5, t - f.nasceu) : 0, c);
    });
  }
  var correr = false;
  function laco() { var t = seg(), vivos = 0; cartoes.forEach(function (e) { if (e.vis) { vivos++; quadro(e, t); } });
    if (vivos && !mq.matches) requestAnimationFrame(laco); else correr = false; }
  function arrancar() { if (!correr) { correr = true; requestAnimationFrame(laco); } }
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (x) { var e = x.target._est; if (!e) return; e.vis = x.isIntersecting;
      if (x.isIntersecting && e.t0 == null && x.intersectionRatio >= .45) e.t0 = seg() + .15; if (x.isIntersecting) quadro(e, seg()); });
    arrancar();
  }, { threshold: [0, .45] });
  [].forEach.call(sec.querySelectorAll('.mc'), function (card) { card.classList.add('espera'); cartoes.push(montar(card, null)); io.observe(card); });
  var larg = document.documentElement.clientWidth;
  window.addEventListener('resize', function () { var w = document.documentElement.clientWidth; if (w === larg) return; larg = w;
    cartoes = cartoes.map(function (e) { var n = montar(e.card, e.t0); n.vis = e.vis; return n; }); arrancar(); });
  if (mq.addEventListener) mq.addEventListener('change', function () { cartoes.forEach(function (e) { quadro(e, seg()); }); arrancar(); });
})();
