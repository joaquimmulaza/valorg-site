# Painel de demonstração (vagas, candidaturas, pedidos, pessoas com acesso, registo de acessos). Dados de exemplo; nada é guardado.
def page(LOGO, ic):
    nav = [('vagas', 'Vagas', 'briefcase'), ('cands', 'Candidaturas', 'file-text'), ('pedidos', 'Pedidos de informação', 'chat-text'),
           ('pessoas', 'Pessoas com acesso', 'users'), ('registo', 'Registo de acessos', 'clock-counter-clockwise')]
    side = ''.join(f'<a href="#{k}" data-v="{k}"{" aria-current=page" if i == 0 else ""}>{ic(n)}{t}</a>' for i, (k, t, n) in enumerate(nav))
    return f'''<!DOCTYPE html><html lang="pt-AO"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Painel · Valor.G Consultoria</title><meta name="robots" content="noindex,nofollow">
<link rel="icon" href="/assets/valorg-favicon.svg" type="image/svg+xml"><link rel="stylesheet" href="/assets/site.css?v=2.10"><link rel="stylesheet" href="/assets/painel.css?v=2.10"></head>
<body class="pn">
<div class="previa" role="note"><div class="wrap"><span><b>Demonstração do painel.</b> Os dados são exemplos e nada é guardado. Na versão final, cada pessoa entra com a sua conta.</span><a href="/">Voltar ao site</a></div></div>
<div id="entrar" class="entrar"><form class="form" id="f-entrar" novalidate><a class="logo" href="/">{LOGO}</a><h1>Entrar no painel</h1>
<div class="campo"><label for="p-email">Email</label><input class="inp" id="p-email" type="email" autocomplete="username" value="gizela@valorg.ao"></div>
<div class="campo"><label for="p-pass">Palavra-passe</label><input class="inp" id="p-pass" type="password" autocomplete="current-password" placeholder="Qualquer texto nesta demonstração"></div>
<div class="enviar"><button class="btn btn-p" type="submit">Entrar</button></div><p class="nota-demo">Na versão final: conta individual, palavra-passe forte e código de verificação para a administradora.</p></form></div>
<div id="app" class="app" hidden>
<aside class="lado"><a class="logo" href="/">{LOGO}</a><nav aria-label="Painel">{side}</nav>
<div class="eu"><b>Gizela Carvalho</b><span>Administradora</span><button class="btn btn-s btn-sm" type="button" id="sair">{ic("sign-out")} Sair</button></div></aside>
<main class="vista" id="conteudo" tabindex="-1">
<section id="vagas" class="v"><div class="cabv"><h1>Vagas</h1><button class="btn btn-p btn-sm" type="button" id="nova">{ic("plus")} Nova vaga</button></div>
<p class="sub">As vagas publicadas aparecem na página Candidatos. Uma vaga fechada sai do site e as candidaturas ficam no painel.</p>
<form class="form fv" id="f-vaga" hidden novalidate><h2>Nova vaga</h2>
<div class="dois-c"><div class="campo"><label for="v-titulo">Título</label><input class="inp" id="v-titulo" required></div>
<div class="campo"><label for="v-area">Área</label><input class="inp" id="v-area" placeholder="Por exemplo, Finanças"></div></div>
<div class="dois-c"><div class="campo"><label for="v-local">Local</label><input class="inp" id="v-local" value="Luanda"></div>
<div class="campo"><label for="v-tipo">Tipo de vínculo</label><select class="inp" id="v-tipo"><option>Contrato a termo</option><option>Contrato sem termo</option><option>Estágio</option><option>Prestação de serviços</option></select></div></div>
<div class="campo"><label for="v-desc">Descrição</label><textarea class="inp" id="v-desc"></textarea></div>
<div class="dois-c"><div class="campo"><label for="v-prazo">Prazo para candidaturas</label><input class="inp" id="v-prazo" type="date"></div>
<div class="campo"><label for="v-estado">Estado</label><select class="inp" id="v-estado"><option value="publicada">Publicada</option><option value="rascunho">Rascunho</option></select></div></div>
<p class="msg-erro" id="v-erro" hidden>{ic("warning-circle")}<span>Escreva o título da vaga</span></p>
<div class="enviar"><button class="btn btn-p" type="submit">Guardar vaga</button><button class="btn btn-s" type="button" id="cancelar">Cancelar</button></div></form>
<div class="tab" role="region" aria-label="Lista de vagas" tabindex="0"><table><thead><tr><th>Vaga</th><th>Local</th><th>Prazo</th><th>Estado</th><th>Candidaturas</th><th><span class="sr">Acções</span></th></tr></thead><tbody id="t-vagas"></tbody></table></div></section>
<section id="cands" class="v" hidden><h1>Candidaturas</h1><p class="sub">Só as pessoas com acesso vêem esta lista. Cada CV aberto fica no registo de acessos.</p>
<div class="tab" role="region" aria-label="Lista de candidaturas" tabindex="0"><table><thead><tr><th>Nome</th><th>Área profissional</th><th>Vaga</th><th>Recebida</th><th>Guardar CV para o futuro</th><th><span class="sr">Acções</span></th></tr></thead><tbody id="t-cands"></tbody></table></div></section>
<section id="pedidos" class="v" hidden><h1>Pedidos de informação</h1><p class="sub">Também chegam a geral@valorg.ao, sem os dados no corpo do email; o pedido completo fica aqui.</p>
<div class="tab" role="region" aria-label="Lista de pedidos" tabindex="0"><table><thead><tr><th>Nome</th><th>Empresa</th><th>Área de interesse</th><th>Recebido</th><th>Estado</th></tr></thead><tbody id="t-pedidos"></tbody></table></div></section>
<section id="pessoas" class="v" hidden><div class="cabv"><h1>Pessoas com acesso</h1><button class="btn btn-p btn-sm" type="button" id="add">{ic("user-plus")} Adicionar pessoa</button></div>
<p class="sub">A administradora adiciona e remove pessoas. Cada pessoa tem a sua conta; quando sai, o acesso é retirado.</p>
<form class="form fv" id="f-pessoa" hidden novalidate><h2>Adicionar pessoa</h2><div class="dois-c"><div class="campo"><label for="p-nome">Nome</label><input class="inp" id="p-nome"></div>
<div class="campo"><label for="p-mail">Email</label><input class="inp" id="p-mail" type="email"></div></div>
<p class="msg-erro" id="pe-erro" hidden>{ic("warning-circle")}<span>Escreva o nome e o email</span></p>
<div class="enviar"><button class="btn btn-p" type="submit">Enviar convite</button><button class="btn btn-s" type="button" id="cancelar2">Cancelar</button></div><p class="nota-demo">Na versão final, a pessoa recebe um email para criar a palavra-passe.</p></form>
<div class="tab" role="region" aria-label="Pessoas com acesso" tabindex="0"><table><thead><tr><th>Nome</th><th>Email</th><th>Papel</th><th><span class="sr">Acções</span></th></tr></thead><tbody id="t-pessoas"></tbody></table></div></section>
<section id="registo" class="v" hidden><h1>Registo de acessos</h1><p class="sub">Quem abriu cada CV, quem entrou no painel e quem mudou acessos. Não se pode apagar.</p>
<div class="tab" role="region" aria-label="Registo de acessos" tabindex="0"><table><thead><tr><th>Quando</th><th>Quem</th><th>O quê</th></tr></thead><tbody id="t-registo"></tbody></table></div></section>
<div class="aviso" id="aviso" role="status" aria-live="polite"></div>
</main></div>
<script src="/assets/painel.js?v=2.10" defer></script></body></html>'''
