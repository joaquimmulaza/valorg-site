/* Painel de demonstração da Valor.G: dados de exemplo em memória; nada é enviado nem guardado. */
(function () {
  'use strict';
  var EU = 'Gizela Carvalho';
  var vagas = [
    { t: 'Técnico(a) de contabilidade (exemplo)', l: 'Luanda', p: '2027-01-31', e: 'publicada', n: 2 },
    { t: 'Assistente administrativo(a) (exemplo)', l: 'Talatona', p: '2027-01-15', e: 'rascunho', n: 0 }
  ];
  var cands = [
    { n: 'Candidato de exemplo 1', a: 'Contabilidade', v: 'Técnico(a) de contabilidade', d: '18/12/2026', f: 'Sim' },
    { n: 'Candidata de exemplo 2', a: 'Contabilidade', v: 'Técnico(a) de contabilidade', d: '19/12/2026', f: 'Não' },
    { n: 'Candidata de exemplo 3', a: 'Recursos humanos', v: 'Candidatura espontânea', d: '19/12/2026', f: 'Sim' }
  ];
  var pedidos = [
    { n: 'Pessoa de exemplo', e: 'Empresa de exemplo, Lda.', a: 'Recrutamento e selecção', d: '19/12/2026', s: 'Por responder' }
  ];
  var pessoas = [
    { n: 'Gizela Carvalho', m: 'gizela@valorg.ao', p: 'Administradora' },
    { n: 'Joaquim Mulaza', m: 'suporte@valorg.ao', p: 'Suporte técnico' }
  ];
  var registo = [];
  function agora() { var d = new Date(); return d.toLocaleDateString('pt-PT') + ' ' + d.toLocaleTimeString('pt-PT', { hour: '2-digit', minute: '2-digit' }); }
  function regista(o) { registo.unshift({ q: agora(), w: EU, o: o }); desenha(); }
  function el(tag, txt) { var e = document.createElement(tag); if (txt != null) e.textContent = txt; return e; }
  function linha(tb, cels) { var tr = el('tr'); cels.forEach(function (c) { var td = el('td'); if (c instanceof Node) td.appendChild(c); else td.textContent = c; tr.appendChild(td); }); tb.appendChild(tr); }
  function bt(txt, fn) { var b = el('button', txt); b.type = 'button'; b.className = 'lk'; b.addEventListener('click', fn); return b; }
  function grupo() { var s = el('span'); Array.prototype.slice.call(arguments).forEach(function (b) { s.appendChild(b); }); return s; }
  function estado(e) { var s = el('span', e === 'publicada' ? 'Publicada' : e === 'fechada' ? 'Fechada' : 'Rascunho'); s.className = 'est ' + (e === 'publicada' ? 'pub' : e === 'fechada' ? 'fech' : ''); return s; }
  function aviso(t) { var a = document.getElementById('aviso'); a.textContent = t; a.classList.add('on'); clearTimeout(aviso.t); aviso.t = setTimeout(function () { a.classList.remove('on'); }, 2600); }
  function desenha() {
    var tv = document.getElementById('t-vagas'); tv.innerHTML = '';
    vagas.forEach(function (v) {
      var acc = v.e === 'publicada'
        ? bt('Fechar', function () { v.e = 'fechada'; regista('Fechou a vaga «' + v.t + '»'); aviso('Vaga fechada: já não aparece no site'); })
        : bt('Publicar', function () { v.e = 'publicada'; regista('Publicou a vaga «' + v.t + '»'); aviso('Vaga publicada na página Candidatos'); });
      linha(tv, [v.t, v.l, v.p ? v.p.split('-').reverse().join('/') : '—', estado(v.e), String(v.n), acc]);
    });
    var tc = document.getElementById('t-cands'); tc.innerHTML = '';
    cands.forEach(function (c) {
      linha(tc, [c.n, c.a, c.v, c.d, c.f, grupo(
        bt('Ver CV', function () { regista('Abriu o CV de ' + c.n); aviso('Na versão final o CV abre aqui. Ficou no registo de acessos.'); }),
        bt('Apagar', function () { cands.splice(cands.indexOf(c), 1); regista('Apagou a candidatura de ' + c.n); aviso('Candidatura e CV apagados'); }))]);
    });
    var tp = document.getElementById('t-pedidos'); tp.innerHTML = '';
    pedidos.forEach(function (p) { linha(tp, [p.n, p.e, p.a, p.d, p.s]); });
    var tpe = document.getElementById('t-pessoas'); tpe.innerHTML = '';
    pessoas.forEach(function (p) {
      linha(tpe, [p.n, p.m, p.p, p.p === 'Administradora' ? '—' : bt('Retirar acesso', function () { pessoas.splice(pessoas.indexOf(p), 1); regista('Retirou o acesso de ' + p.n); aviso('Acesso retirado'); })]);
    });
    var tr = document.getElementById('t-registo'); tr.innerHTML = '';
    if (!registo.length) linha(tr, ['—', '—', 'Ainda sem registos nesta demonstração. Abra um CV para ver um.']);
    registo.forEach(function (r) { linha(tr, [r.q, r.w, r.o]); });
  }
  // Entrar / sair
  document.getElementById('f-entrar').addEventListener('submit', function (e) {
    e.preventDefault(); document.getElementById('entrar').hidden = true; document.getElementById('app').hidden = false;
    regista('Entrou no painel'); document.getElementById('conteudo').focus();
  });
  document.getElementById('sair').addEventListener('click', function () { document.getElementById('app').hidden = true; document.getElementById('entrar').hidden = false; });
  // Navegação
  var links = document.querySelectorAll('.lado nav a');
  function mostra(v) {
    document.querySelectorAll('.v').forEach(function (s) { s.hidden = s.id !== v; });
    links.forEach(function (a) { if (a.dataset.v === v) a.setAttribute('aria-current', 'page'); else a.removeAttribute('aria-current'); });
  }
  links.forEach(function (a) { a.addEventListener('click', function (e) { e.preventDefault(); mostra(a.dataset.v); document.getElementById('conteudo').focus(); }); });
  // Nova vaga
  var fv = document.getElementById('f-vaga');
  document.getElementById('nova').addEventListener('click', function () { fv.hidden = false; document.getElementById('v-titulo').focus(); });
  document.getElementById('cancelar').addEventListener('click', function () { fv.hidden = true; fv.reset(); });
  fv.addEventListener('submit', function (e) {
    e.preventDefault(); var t = document.getElementById('v-titulo').value.trim(), err = document.getElementById('v-erro');
    err.hidden = !!t; if (!t) { document.getElementById('v-titulo').setAttribute('aria-invalid', 'true'); document.getElementById('v-titulo').focus(); return; }
    document.getElementById('v-titulo').removeAttribute('aria-invalid');
    var est = document.getElementById('v-estado').value;
    vagas.unshift({ t: t, l: document.getElementById('v-local').value || 'Luanda', p: document.getElementById('v-prazo').value, e: est, n: 0 });
    regista((est === 'publicada' ? 'Publicou' : 'Criou em rascunho') + ' a vaga «' + t + '»'); fv.reset(); fv.hidden = true;
    aviso(est === 'publicada' ? 'Vaga publicada na página Candidatos' : 'Vaga guardada em rascunho');
  });
  // Pessoas
  var fp = document.getElementById('f-pessoa');
  document.getElementById('add').addEventListener('click', function () { fp.hidden = false; document.getElementById('p-nome').focus(); });
  document.getElementById('cancelar2').addEventListener('click', function () { fp.hidden = true; fp.reset(); });
  fp.addEventListener('submit', function (e) {
    e.preventDefault(); var n = document.getElementById('p-nome').value.trim(), m = document.getElementById('p-mail').value.trim();
    var err = document.getElementById('pe-erro'); err.hidden = !!(n && m); if (!n || !m) return;
    pessoas.push({ n: n, m: m, p: 'Equipa' }); regista('Deu acesso a ' + n); fp.reset(); fp.hidden = true; aviso('Convite preparado (nesta demonstração não é enviado)');
  });
  desenha();
})();
