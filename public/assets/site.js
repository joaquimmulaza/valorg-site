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
