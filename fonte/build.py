# v3.3.1 (31/12/2026): haste de A nossa história dentro da coluna do título.
# v3.3 (31/12/2026): Modelos de colaboração com haste e folhas; visto desenhado.
# v3.2 (31/12/2026): haste em A nossa história (opção 1) e vento novo nas folhas.
# v3.1 (31/12/2026): alterações da Gizela (docx de 31/12 e WhatsApp).
# v3.0 (29/12/2026): visual da proposta da Gizela (mais imagens, menos texto) sobre a nossa estrutura de 6 páginas.
# Gera a v1 (pré-visualização) do site da Valor.G em ../www a partir do manual de UI/UX v1.1.
# Ícones: Phosphor (MIT), em fonte/phosphor. Nunca Lucide. Logótipos: ficheiros oficiais em identidade/final/svg, sem redesenho.
import re, json
from pathlib import Path
B = Path(__file__).resolve().parent
OUT = B.parent / 'www'
ID = Path('/mnt/project-files/valor-g/identidade/final/svg')

def logo(name, label='Valor.G Consultoria'):
    s = (ID / f'{name}.svg').read_text()
    s = re.sub(r'<metadata.*?</metadata>', '', s, flags=re.S)
    s = re.sub(r'\s(width|height)="[^"]*"', '', s, count=2)
    s = re.sub(r'\sxmlns:c2pa="[^"]*"', '', s)
    return s.replace('<svg ', f'<svg role="img" aria-label="{label}" ', 1)
LOGO = logo('valorg-horizontal-sem-assinatura-cor')
LOGO_NEG = logo('valorg-horizontal-negativo')

def ic(name, cls='ic'):
    s = (B / 'phosphor' / f'{name}.svg').read_text().strip()
    s = re.sub(r'<metadata.*?</metadata>', '', s, flags=re.S)
    s = re.sub(r'\sxmlns:c2pa="[^"]*"', '', s)
    return s.replace('<svg ', f'<svg class="{cls}" aria-hidden="true" focusable="false" ', 1)

LEAF = '<svg viewBox="50 2 20 27" aria-hidden="true"><path d="M60 28C68.25 21 66.19 8.5 60 3C53.81 8.5 51.75 21 60 28Z" fill="#2F7C78"/></svg>'
LEAF_G = '<svg viewBox="50 2 20 27" aria-hidden="true"><path d="M60 28C68.25 21 66.19 8.5 60 3C53.81 8.5 51.75 21 60 28Z" fill="#8A6A2E"/></svg>'
def crown(teal='#6FB3AC'):
    L = [('M60.00 28.00 C68.25 21.00 66.19 8.50 60.00 3.00 C53.81 8.50 51.75 21.00 60.00 28.00Z', '#C49A4C'),
         ('M50.46 30.74 C53.49 21.25 45.78 12.50 38.27 11.23 C36.13 18.54 40.61 29.30 50.46 30.74Z', '#C49A4C'),
         ('M69.54 30.74 C79.39 29.30 83.87 18.54 81.73 11.23 C74.22 12.50 66.51 21.25 69.54 30.74Z', '#C49A4C'),
         ('M43.82 38.11 C41.68 29.72 31.97 26.82 25.85 29.34 C27.63 35.72 35.90 41.59 43.82 38.11Z', teal),
         ('M76.18 38.11 C84.10 41.59 92.37 35.72 94.15 29.34 C88.03 26.82 78.32 29.72 76.18 38.11Z', teal)]
    order = [3, 1, 0, 2, 4]
    out = ''
    for i, k in enumerate(order):
        d, c = L[k]
        m = re.match(r'M([\d.]+) ([\d.]+)', d)
        ouro = ' ouro' if c == '#C49A4C' else ''
        out += f'<path class="f f{i}{ouro}" style="transform-origin:{_orig(d, float(m.group(1)), float(m.group(2)))}" d="{d}" fill="{c}"/>'
    return '<svg viewBox="24 1 72 42" aria-hidden="true">' + out + '</svg>'

SERV = [('estrategia', 'Estratégia de RH', 'Traduzimos a estratégia da empresa num plano de RH concreto, com prioridades, políticas e indicadores que a direcção acompanha.'),
 ('organizacional', 'Desenvolvimento organizacional', 'Diagnosticamos a estrutura, as funções e a cultura e desenhamos o modelo organizacional que sustenta o crescimento e a mudança.'),
 ('recrutamento', 'Recrutamento e selecção', 'Definimos o perfil a partir do que a função tem de entregar e avaliamos competências com método, da atracção à integração.'),
 ('desenvolvimento', 'Desenvolvimento de pessoas', 'Desenhamos modelos de competências, avaliação de desempenho e planos de carreira e sucessão ligados aos objectivos do negócio.'),
 ('compensacao', 'Compensação e benefícios', 'Desenhamos a política salarial, a estrutura de funções e os benefícios com base no mercado e na capacidade da empresa.'),
 ('salarios', 'Processamento salarial', 'Organizamos o processo salarial com controlos, calendário e relatórios para a gestão, de acordo com a legislação angolana.'),
 ('administracao', 'Administração de RH', 'Revemos processos, contratos-tipo e obrigações legais e criamos procedimentos que dão segurança à empresa e aos colaboradores.')]
PART = [('carreira', 'Orientação de carreira', 'Analisamos o seu percurso, as suas competências e os seus objectivos e definimos um plano de carreira realista para o mercado angolano.'),
 ('curriculo', 'Revisão de currículo', 'Reestruturamos o CV para evidenciar resultados e competências, com o olhar de quem recruta.'),
 ('entrevistas', 'Preparação para entrevistas', 'Simulamos entrevistas com perguntas reais e trabalhamos a forma de apresentar a sua experiência e o seu valor.')]
# área: (pilar, título de benefício, resultado)
DET = {
 'estrategia': ('Estratégia e organização', 'Pessoas alinhadas com os objectivos do negócio', 'decisões sobre pessoas baseadas em dados e ligadas às metas da empresa.'),
 'organizacional': ('Estratégia e organização', 'Uma organização preparada para crescer', 'papéis claros, equipas alinhadas e uma cultura que apoia a estratégia.'),
 'recrutamento': ('Atrair e desenvolver talento', 'As pessoas certas, à primeira', 'menos contratações erradas e menos tempo com funções por preencher.'),
 'desenvolvimento': ('Atrair e desenvolver talento', 'Talento que cresce dentro de casa', 'equipas mais produtivas, líderes preparados e menos saídas de pessoas-chave.'),
 'compensacao': ('Reconhecer e gerir com rigor', 'Pagar de forma justa, competitiva e sustentável', 'custos com pessoal sob controlo e mais capacidade de atrair e reter talento.'),
 'salarios': ('Reconhecer e gerir com rigor', 'Salários certos, sempre a tempo', 'menos erros e riscos legais e informação fiável sobre o custo das pessoas.'),
 'administracao': ('Reconhecer e gerir com rigor', 'Uma gestão de pessoas organizada e em conformidade', 'menos risco laboral e uma base de RH pronta para inspecções e auditorias.'),
 'carreira': ('Para particulares', 'Um plano claro para o próximo passo', 'decisões de carreira com direcção e prioridades.'),
 'curriculo': ('Para particulares', 'Um CV que mostra o seu valor', 'uma candidatura que se destaca na triagem.'),
 'entrevistas': ('Para particulares', 'Chegar à entrevista preparado', 'mais segurança e clareza diante de quem decide.')}
PILARES = ['Estratégia e organização', 'Atrair e desenvolver talento', 'Reconhecer e gerir com rigor']
NAV = [('sobre', 'Sobre nós'), ('servicos', 'Serviços'), ('candidatos', 'Candidatos'), ('contacto', 'Contactos')]
TEL = '+244 966 424 185'; TEL_H = '+244966424185'; EMAIL = 'geral@valorg.ao'
MORADA = 'Condomínio Belas Business Park, V, Torre Cuanza Sul, 6.º piso, Bairro Talatona, Luanda'

def previa():
    return ('<div class="previa" role="note"><div class="wrap"><span><b>Versão 3.3 de teste.</b> Os textos são propostas e os formulários não enviam nem guardam dados.</span>'
            '<a href="painel.html">Ver o painel de vagas e candidaturas</a></div></div>')

def header(cur=None):
    nav = ''.join(f'<a href="{k}.html"{" aria-current=\"page\"" if k == cur else ""}>{t}</a>' for k, t in NAV)
    fnav = ''.join(f'<a href="{k}.html"{" aria-current=\"page\"" if k == cur else ""}>{t}</a>' for k, t in [('index', 'Início')] + NAV)
    return (f'<a class="saltar" href="#conteudo">Saltar para o conteúdo</a>{previa()}'
            f'<header class="top"><div class="wrap"><a class="logo" href="index.html">{LOGO}</a><nav class="nav" aria-label="Principal">{nav}'
            f'<a class="btn btn-p btn-sm" href="contacto.html">Agendar reunião</a></nav>'
            f'<button class="menu-btn" type="button" aria-expanded="false" aria-controls="folha" aria-label="Abrir menu">{ic("list")}</button></div></header>'
            f'<div class="folha" id="folha" hidden role="dialog" aria-modal="true" aria-label="Menu"><div class="wrap"><div class="t"><a class="logo" href="index.html">{LOGO}</a>'
            f'<button class="menu-btn fechar" type="button" aria-label="Fechar menu">{ic("x")}</button></div><nav aria-label="Principal">{fnav}</nav>'
            f'<a class="btn btn-p" href="contacto.html">Agendar reunião</a><p class="ct">{TEL}<br>{EMAIL}</p></div></div>')

FOOT = (f'<footer class="pe dark"><div class="wrap"><div class="grid"><div><a class="logo" href="index.html">{LOGO_NEG}</a>'
        '<p class="sub" style="margin-top:20px;max-width:22em">Pessoas com estratégia. Resultados com valor.</p><p class="sub" style="margin-top:8px;max-width:22em">Consultoria de recursos humanos para empresas e particulares, em Luanda.</p></div>'
        '<div><h2 class="h4" style="font:600 15px/1.4 var(--f-texto);color:var(--agua-nevoa);margin-bottom:14px">Páginas</h2><ul>' + ''.join(f'<li><a href="{k}.html">{t}</a></li>' for k, t in NAV) + '</ul></div>'
        f'<div><h2 style="font:600 15px/1.4 var(--f-texto);color:var(--agua-nevoa);margin-bottom:14px">Contactos</h2><ul><li><a href="mailto:{EMAIL}">{EMAIL}</a></li>'
        f'<li><a href="tel:{TEL_H}">{TEL}</a> (telefone)</li><li><a href="https://wa.me/{TEL_H[1:]}">WhatsApp {TEL}</a></li>'
        f'<li>{MORADA}</li><li class="li">{ic("linkedin-logo")}LinkedIn <span class="ph">conta a criar</span></li></ul></div></div>'
        '<div class="base"><span>© 2026 Valor.G Consultoria</span><span><a href="privacidade.html" style="text-decoration:underline">Política de privacidade</a></span></div></div></footer>')

SITE = 'https://valorg.ao'
LANCADO = False  # no lançamento: True (tira noindex e abre o robots.txt)
LD_ORG = {"@context": "https://schema.org", "@type": "ProfessionalService", "@id": SITE + "/#valorg",
  "name": "Valor.G Consultoria", "url": SITE + "/", "logo": SITE + "/assets/valorg-logo.png", "image": SITE + "/assets/og-valorg.png",
  "description": "Consultoria de recursos humanos em Luanda para empresas e particulares: estratégia de RH, recrutamento e selecção, desenvolvimento de pessoas, compensação, processamento salarial, orientação de carreira, revisão de currículo e preparação para entrevistas.", "slogan": "Pessoas com estratégia. Resultados com valor.",
  "email": EMAIL, "telephone": TEL_H,
  "address": {"@type": "PostalAddress", "streetAddress": "Condomínio Belas Business Park, Torre Cuanza Sul, 6.º piso", "addressLocality": "Talatona, Luanda", "addressCountry": "AO"},
  "areaServed": [{"@type": "City", "name": "Luanda"}, {"@type": "Country", "name": "Angola"}],
  "founder": {"@type": "Person", "name": "Gizela Carvalho"}, "knowsLanguage": "pt",
  "hasOfferCatalog": {"@type": "OfferCatalog", "name": "Serviços de recursos humanos", "itemListElement": [
    {"@type": "Offer", "itemOffered": {"@type": "Service", "name": t, "url": f"{SITE}/servicos/#{k}", "audience": {"@type": "BusinessAudience" if (k, t, s) in SERV else "Audience", "audienceType": "Empresas" if (k, t, s) in SERV else "Particulares"}}} for k, t, s in SERV + PART]}}

def url(slug): return SITE + ('/' if slug == 'index' else f'/{slug}/')
def doc(title, desc, body, cur=None, slug='index', crumbs=None):
    ld = [LD_ORG] if slug == 'index' else []
    if crumbs:
        ld.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate([("Início", SITE + "/")] + crumbs)]})
    ldh = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    robots = 'index,follow' if LANCADO else 'noindex,nofollow'
    return f'''<!DOCTYPE html><html lang="pt-AO"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="{robots}"><link rel="canonical" href="{url(slug)}">
<meta property="og:type" content="website"><meta property="og:locale" content="pt_AO"><meta property="og:site_name" content="Valor.G Consultoria">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="{url(slug)}"><meta property="og:image" content="{SITE}/assets/og-valorg.png">
<meta name="twitter:card" content="summary_large_image"><meta name="theme-color" content="#0E3B43">
<link rel="preload" href="/assets/fonts/Manrope.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="/assets/fonts/Jost.woff2" as="font" type="font/woff2" crossorigin>
<link rel="icon" href="/assets/valorg-favicon.svg" type="image/svg+xml"><link rel="icon" href="/assets/favicon.ico" sizes="any"><link rel="apple-touch-icon" href="/assets/valorg-favicon-180.png">
<link rel="stylesheet" href="/assets/site.css?v=3.3.1">{ldh}</head><body>{header(cur)}<main id="conteudo" tabindex="-1">{body}</main>{FOOT}
<script src="/assets/site.js?v=3.3.1" defer></script></body></html>'''

def limpa(h):
    # URLs limpas e absolutas
    h = h.replace('href="index.html"', 'href="/"').replace('href="painel.html"', 'href="/painel/"')
    h = re.sub(r'href="(servicos|sobre|candidatos|contacto|privacidade)\.html', r'href="/\1/', h)
    return h

def li_leaf(t, s=''):
    return f'<li>{LEAF}<b>{t}</b><span>{s}</span></li>' if s else f'<li>{LEAF}{t}</li>'
# Fotografia temporária do herói (Pexels 9489091, Monstera Production, licença Pexels: uso comercial sem atribuição).
# Para trocar: substituir assets/img/equipa.webp (920x860) e equipa-460.webp (460x430). Ver FOTOS.md.
PH_FOTO = ('<img src="/assets/img/equipa.webp" srcset="/assets/img/equipa-460.webp 460w, /assets/img/equipa.webp 920w" '
           'sizes="(max-width: 960px) 92vw, 480px" width="920" height="860" fetchpriority="high" decoding="async" '
           'alt="Quatro profissionais a analisar documentos juntos numa mesa de reuniões">')
# Retrato oficial da fundadora (enviado pelo cliente a 21/12/2026). Original em referencias/retrato-gizela/.
PH_RETRATO = ('<img src="/assets/img/gizela-carvalho.webp" srcset="/assets/img/gizela-carvalho-480.webp 480w, /assets/img/gizela-carvalho.webp 860w" '
              'sizes="(max-width: 960px) 92vw, 430px" width="860" height="1065" loading="lazy" decoding="async" '
              'alt="Gizela Carvalho, fundadora da Valor.G">')
VALORES = '''<div class="vals"><div><h3>Credibilidade</h3><p>Dizemos o que fazemos e fazemos o que dizemos.</p></div>
<div><h3>Confiança</h3><p>Tratamos cada empresa e cada candidato com discrição e respeito.</p></div>
<div><h3>Amor pelo capital humano</h3><p>As pessoas são o maior valor de qualquer organização.</p></div></div>'''
CTA = f'''<section class="cta sand"><div class="wrap"><div><h2 class="h1">Vamos valorizar o capital humano da sua organização?</h2>
<p class="lead sub sem">A primeira conversa é sem compromisso.</p></div><a class="btn btn-p" href="contacto.html">Fale connosco</a></div></section>'''
NUMEROS = '''<section class="numeros" aria-label="A Valor.G em números"><div class="wrap"><ul>
<li><b>14 anos</b><span>de experiência em recursos humanos, da área técnica à direcção</span></li>
<li><b>5 sectores</b><span>Serviços, saúde, seguros, retalho e construção</span></li>
<li><b>Empresas e particulares</b><span>Para organizações e para quem quer crescer profissionalmente</span></li></ul></div></section>'''
PASSOS = '''<ol class="passos trab">
<li><b>Diagnóstico</b><span>Ouvimos, analisamos e identificamos as prioridades.</span></li>
<li><b>Proposta à medida</b><span>Plano de acção com objectivos, prazos e indicadores claros.</span></li>
<li><b>Implementação e acompanhamento</b><span>Executamos consigo e medimos o impacto nas pessoas e no negócio.</span></li></ol>'''
def lista_num(items, base):
    return '<ul class="servs num">' + ''.join(f'<li><b><a href="{base}#{k}">{t}</a></b><span><strong class="tb">{DET[k][1]}.</strong> {d}</span></li>' for k, t, d in items) + '</ul>'
CIT_EXEMPLO = '<span class="ph-nota">Citação de exemplo, a validar com a Gizela</span>'

ARVORE_BODY=('M60 64.5 C66 54 80 40.5 94 40 C78 53 64.4 72 64.4 86 C64.4 97 68 103.6 77 104 L43 104 C52 103.6 55.599999999999994 97 55.6 86 C55.599999999999994 72 42 53 26 40 C40 40.5 54 54 60 64.5Z', '#F7F3EC')
ARVORE_HEAD=('60', '46', '7.6', '#F7F3EC')
ARVORE_LEAVES=[('M60.00 28.00 C68.25 21.00 66.19 8.50 60.00 3.00 C53.81 8.50 51.75 21.00 60.00 28.00Z', '#C49A4C'), ('M50.46 30.74 C53.49 21.25 45.78 12.50 38.27 11.23 C36.13 18.54 40.61 29.30 50.46 30.74Z', '#C49A4C'), ('M69.54 30.74 C79.39 29.30 83.87 18.54 81.73 11.23 C74.22 12.50 66.51 21.25 69.54 30.74Z', '#C49A4C'), ('M43.82 38.11 C41.68 29.72 31.97 26.82 25.85 29.34 C27.63 35.72 35.90 41.59 43.82 38.11Z', '#6FB3AC'), ('M76.18 38.11 C84.10 41.59 92.37 35.72 94.15 29.34 C88.03 26.82 78.32 29.72 76.18 38.11Z', '#6FB3AC')]

def _bbox(d):
    nums = [float(x) for x in re.findall(r'-?[\d.]+', d)]
    pts = list(zip(nums[0::2], nums[1::2]))
    # amostra as curvas cúbicas (M p0 C c1 c2 p3 C ...)
    out = [pts[0]]; cur = pts[0]; rest = pts[1:]
    for k in range(0, len(rest) - 2, 3):
        c1, c2, p3 = rest[k], rest[k + 1], rest[k + 2]
        for t in [i / 40 for i in range(41)]:
            mt = 1 - t
            out.append((mt**3*cur[0] + 3*mt*mt*t*c1[0] + 3*mt*t*t*c2[0] + t**3*p3[0], mt**3*cur[1] + 3*mt*mt*t*c1[1] + 3*mt*t*t*c2[1] + t**3*p3[1]))
        cur = p3
    xs = [a for a, b in out]; ys = [b for a, b in out]
    return min(xs), min(ys), max(xs), max(ys)
def _orig(d, px, py):
    x0, y0, x1, y1 = _bbox(d)
    return f'{(px - x0) / (x1 - x0) * 100:.1f}% {(py - y0) / (y1 - y0) * 100:.1f}%'

def arvore():
    # Símbolo oficial (identidade/final/svg/valorg-simbolo-negativo.svg): mesmas formas e cores, sem a transformação de grupo.
    # Animação: o tronco (a pessoa) cresce, a cabeça aparece, as folhas brotam da pessoa e depois balançam numa brisa leve.
    cx, cy, r, cf = ARVORE_HEAD
    folhas = ''
    for i, (d, c) in enumerate(ARVORE_LEAVES):
        m = re.match(r'M([\d.]+) ([\d.]+)', d); bx, by = float(m.group(1)), float(m.group(2))
        ouro = ' ouro' if c.upper() == '#C49A4C' else ''
        folhas += (f'<g class="cresce c{i}" style="transform-origin:{_orig(d, float(cx), float(cy))}">'
                   f'<path class="balanca b{i}{ouro}" style="transform-origin:{_orig(d, bx, by)}" d="{d}" fill="{c}"/></g>')
    return (f'<svg class="vg-arvore" viewBox="20 -2 80 108" role="img" aria-label="Símbolo da Valor.G: uma pessoa de braços abertos, com folhas a crescer">'
            f'<path class="tronco" d="{ARVORE_BODY[0]}" fill="{ARVORE_BODY[1]}"/><circle class="cabeca" cx="{cx}" cy="{cy}" r="{r}" fill="{cf}"/>{folhas}</svg>')


# ===== v3.0: peças visuais da proposta da Gizela (29/12/2026), com o texto dela, ícones Phosphor e fotos reais (FOTOS.md) =====
def foto(nome, w, h, alt, sizes, eager=False, cls=''):
    lw = w // 2
    lz = 'fetchpriority="high"' if eager else 'loading="lazy"'
    c = f' class="{cls}"' if cls else ''
    return (f'<img{c} src="/assets/img/{nome}.webp" srcset="/assets/img/{nome}-{lw}.webp {lw}w, /assets/img/{nome}.webp {w}w" '
            f'sizes="{sizes}" width="{w}" height="{h}" {lz} decoding="async" alt="{alt}">')
def F_APERTO(eager=False):
    return foto('aperto-mao', 1344, 896, 'Uma profissional sorri e aperta a mão a quem a recebe numa reunião', '(max-width: 960px) 100vw, 50vw', eager)
F_EQUIPA = foto('equipa-unida', 1344, 896, 'Uma equipa de profissionais junta as mãos ao centro, num gesto de união', '(max-width: 960px) 100vw, 50vw', True)
F_MAOS = foto('maos-no-ar', 660, 990, 'Mãos de colegas no ar, num cumprimento de celebração', '(max-width: 960px) 100vw, 45vw')
F_CONVERSA = foto('conversa', 1344, 896, 'Duas profissionais conversam à vontade, com um café', '100vw', True)

DESAFIOS = [('user-focus', 'Funções críticas por preencher', 'recrutamento', 'Recrutamento e selecção'),
            ('door-open', 'Saída de talento', 'compensacao', 'Compensação e benefícios'),
            ('trend-down', 'Desempenho abaixo do esperado', 'desenvolvimento', 'Desenvolvimento de pessoas'),
            ('scales', 'Risco laboral', 'administracao', 'Administração de RH')]
def desafios():
    lis = ''.join(f'<li><a href="servicos.html#{k}">{ic(i)}<b>{t}</b><span>{ic("arrow-right", "ic-seta")}{sv}</span></a></li>' for i, t, k, sv in DESAFIOS)
    return (f'<section class="desaf"><div class="wrap"><h2 class="h1">Respostas para os principais desafios de RH</h2>'
            f'<ul>{lis}</ul></div></section>')

# Árvore com os 7 serviços: o símbolo tem 5 folhas, uma ou duas por grupo de serviços (pilar).
# folhas: 0 centro (ouro), 1 esquerda (ouro), 2 direita (ouro), 3 esquerda (água), 4 direita (água)
GRUPO_FOLHAS = {'Estratégia e organização': ('esq', '1 3'), 'Atrair e desenvolver talento': ('cen', '0'), 'Reconhecer e gerir com rigor': ('dir', '2 4')}
def arvore_servicos():
    grupos = ''
    for n, pil in enumerate(PILARES):
        lado, fs = GRUPO_FOLHAS[pil]
        lis = ''.join(f'<li><a href="servicos.html#{k}" data-folhas="{fs}"{" class=\"filho\"" if k in FILHO else ""}>{t}</a></li>' for k, t, d in _ordem_pilar(pil))
        grupos += f'<div class="ag ag-{lado}"><span class="ag-n">{pil}</span><ul>{lis}</ul></div>'
    return (f'<section class="arv dark"><div class="wrap"><h2 class="h1">Uma visão integrada do capital humano</h2>'
            f'<div class="arv-g">{grupos}<div class="arv-t">{arvore()}</div></div>'
            f'<p class="arv-lk"><a class="btn btn-s" href="servicos.html">Ver todos os serviços</a></p></div></section>')

def carreira():
    return (f'<section class="pf"><div class="pf-f">{F_APERTO()}</div><div class="pf-x"><span class="olho">Para profissionais</span>'
            '<h2 class="h1">Desenvolvimento de carreira</h2><p class="lead">Orientação, currículo e preparação para entrevistas, em acompanhamento individual.</p>'
            '<div class="acts"><a class="btn btn-p" href="servicos.html#particulares">Serviços para profissionais</a></div></div></section>')

def topo_foto(migalha, h1, lead, img, extra=''):
    return (f'<section class="tf dark"><div class="tf-x"><p class="migalha">{migalha}</p><h1 class="h-display">{h1}</h1>'
            f'<p class="lead sub">{lead}</p>{extra}</div><div class="tf-f">{img}</div></section>')

SECT = [('briefcase', 'Serviços'), ('heartbeat', 'Saúde'), ('shield-check', 'Seguros'), ('storefront', 'Retalho'), ('hard-hat', 'Construção')]
def sectores():
    return '<ul class="sect-ic" aria-label="Experiência em">' + ''.join(f'<li>{ic(i)}<span>{t}</span></li>' for i, t in SECT) + '</ul>'

TILES = [('target', 'estrategia', 'Plano, políticas e indicadores alinhados com o negócio.', 't-a'),
         ('tree-structure', 'organizacional', 'Estrutura e funções preparadas para o crescimento.', 't-b'),
         ('user-focus', 'recrutamento', 'Do perfil da função à integração do candidato.', 't-c'),
         ('plant', 'desenvolvimento', 'Competências, desempenho, carreira e sucessão.', 't-d'),
         ('hand-coins', 'compensacao', 'Política salarial equitativa e sustentável.', 't-b'),
         ('receipt', 'salarios', 'Rigor, calendário e relatórios de gestão.', 't-c'),
         ('folder-user', 'administracao', 'Processos, contratos e conformidade legal.', 't-a')]
def mosaico():
    nome = {k: t for k, t, d in SERV}
    tl = ''.join(f'<a class="ti {c}" href="#{k}">{ic(i)}<h3>{nome[k]}</h3><p>{f}</p></a>' for i, k, f, c in TILES)
    tl += f'<a class="ti t-g" href="contacto.html?quem=empresa"><h3>Solicitar proposta</h3><p>Solução ajustada à sua organização.</p>{ic("arrow-right", "ic-seta")}</a>'
    return f'<section class="tl" aria-label="Serviços para empresas"><div class="tl-g">{tl}</div></section>'


def modelos():
    # Pedido da Gizela (31/12/2026, ponto 3.2): conteúdo igual à imagem dela.
    p1 = ('<ol class="tempo t-proj" aria-label="Como decorre um projecto">'
          '<li><span class="bola">1</span><span class="rot">Ouvimos</span></li><li><span class="bola">2</span><span class="rot">Executamos</span></li>'
          '<li><span class="bola fim"><svg class="ic" aria-hidden="true" focusable="false" viewBox="0 0 256 256"><path class="visto" pathLength="1" d="M40 144 L96 200 L224 72"/></svg></span><span class="rot">Entregamos</span></li></ol>')
    p2 = ('<ol class="tempo t-cont" aria-label="Como decorre o acompanhamento">'
          '<li><span class="bola"></span><span class="rot">Mês 1</span></li><li><span class="bola"></span><span class="rot">Mês 2</span></li><li><span class="bola"></span><span class="rot">Mês 3…</span></li></ol>')
    def cart(t, f, linha, ideal, ex):
        return (f'<article class="mc"><h3>{t}</h3><p class="mc-f">{f}</p>{linha}<dl><dt>Ideal para si se</dt><dd>{ideal}</dd>'
                f'<dt>Por exemplo</dt><dd>{ex}</dd></dl></article>')
    return ('<section class="mods"><div class="wrap"><h2 class="h1">Modelos de colaboração</h2><div class="mods-g">'
            + cart('Projecto à medida', 'Resolvemos uma necessidade concreta, com início, fim e resultados combinados consigo.', p1,
                   'tem um objectivo definido e quer vê-lo concretizado.', 'recrutar para uma função-chave ou rever a política de compensação e benefícios.')
            + cart('Acompanhamento contínuo', 'Estamos ao seu lado todos os meses, sem os custos fixos de um departamento interno.', p2,
                   'quer apoio regular de quem conhece a sua equipa.', 'processamento salarial, administração de RH ou apoio estratégico à direcção.')
            + '</div></div></section>')

def passos_ic(itens=None):
    if itens is None:
        itens = [('magnifying-glass', 'Diagnóstico', 'Ouvimos, analisamos e identificamos as prioridades.'),
                 ('clipboard-text', 'Proposta à medida', 'Plano de acção com objectivos, prazos e indicadores claros.'),
                 ('chart-line-up', 'Implementação e acompanhamento', 'Executamos consigo e medimos o impacto nas pessoas e no negócio.')]
    return '<ol class="passos-ic">' + ''.join(f'<li><span class="pi">{ic(i)}</span><b>{b}</b><span>{t}</span></li>' for i, b, t in itens) + '</ol>'

VALORES_COR = ('<ul class="vl">'
               '<li><h3>Credibilidade</h3><p>Compromissos claros e cumpridos.</p></li>'
               '<li><h3>Confiança</h3><p>Discrição em cada processo.</p></li>'
               '<li><h3>Amor pelo capital humano</h3><p>As pessoas no centro das decisões.</p></li></ul>')
CITACAO = ('<section class="fu dark"><div class="fu-f">' + F_MAOS + '</div><div class="fu-x"><blockquote class="cit">'
           '“Quando as pessoas crescem, o negócio cresce com elas.”<footer>Gizela Carvalho</footer></blockquote></div></section>')

# Blocos que saíram da página inicial na v2.11 (pedido da Gizela, 21/12/2026: inicial curta).
# O texto é o mesmo, aprovado; só mudou de página.
PARA_QUEM = f'''<section class="pq"><div class="wrap"><span class="olho">Para quem trabalhamos</span><h2 class="h1">Para empresas que querem crescer e profissionais que querem avançar</h2><div class="dois">
<div class="painel" id="para-empresas"><span class="olho">Para empresas</span><h3>O RH de que a sua empresa precisa, quando precisa.</h3>
<p>Soluções estratégicas e integradas de Recursos Humanos, ajustadas à realidade e às prioridades do seu negócio, seja qual for a dimensão ou o sector.</p>
<p>Uma equipa de especialistas para gerir, estruturar e desenvolver o seu capital humano, sem os custos fixos de um departamento interno.</p>
<p><b style="color:var(--tinta)">Mais estratégia, mais flexibilidade e mais valor para o seu negócio.</b></p><ul>
{li_leaf("Contratações certas à primeira, sem o custo de um erro")}{li_leaf("Salários e benefícios justos, competitivos e sustentáveis")}{li_leaf("Equipas motivadas, que ficam e fazem crescer o negócio")}</ul>
<p style="margin:-12px 0 24px">Projecto pontual ou acompanhamento mensal: escolha o que se ajusta à fase da sua empresa.</p>
<a class="btn btn-p" href="contacto.html?quem=empresa">Pedir proposta à medida</a></div>
<div class="painel" id="para-profissionais"><span class="olho">Para profissionais</span><h3>O seu próximo passo, com quem está do outro lado da mesa</h3><p>Veja a sua candidatura pelos olhos de quem decide a contratação.</p><ul>
{li_leaf("Orientação de carreira")}{li_leaf("Currículo que se destaca")}{li_leaf("Preparação para entrevistas")}</ul>
<a class="btn btn-s" href="contacto.html?area=carreira">Marcar sessão de carreira</a></div></div></div></section>'''
APRESENTACAO = f'''<section class="hist dark"><div class="wrap"><div class="foto retrato">{PH_RETRATO}</div><div>
<h2 class="h1">A Valor.G existe para provar que valorizar as pessoas traz resultados.</h2>
<p class="lead sub" style="margin-top:20px">Levamos às empresas e aos profissionais 14 anos de experiência em recursos humanos, com soluções práticas, próximas e orientadas para o negócio.</p>
<p class="sect-t">Experiência em:</p>
{sectores()}</div></div></section>'''

def _porta(cls, icone, olho, tit, frase, itens, href, rotulo):
    lis = ''.join(f'<li>{ic("check", "ic-v")}<span>{t}</span></li>' for t in itens)
    return (f'<a class="porta {cls}" href="{href}"><span class="porta-ic">{ic(icone)}</span><span class="olho">{olho}</span>'
            f'<h3>{tit}</h3><p>{frase}</p><ul>{lis}</ul><span class="porta-lk">{rotulo}{ic("arrow-right", "ic-seta")}</span></a>')

def _resumo():
    cols = ''
    for n, pil in enumerate(PILARES):
        lis = ''.join(f'<li><a href="servicos.html#{k}">{t}{ic("arrow-right", "ic-seta")}</a></li>' for k, t, d in _ordem_pilar(pil))
        cols += f'<div class="rs-col"><span class="rs-n">{n+1:02d}</span><h3>{pil}</h3><ul>{lis}</ul></div>'
    lis = ''.join(f'<li><a href="servicos.html#{k}">{t}{ic("arrow-right", "ic-seta")}</a></li>' for k, t, d in PART)
    cols += f'<div class="rs-col rs-part"><span class="rs-n">{ic("users")}</span><h3>Para particulares</h3><ul>{lis}</ul></div>'
    return f'<div class="rs-grid">{cols}</div>'

def home():
    # v3.0: topo, números, desafios (empresas), árvore com os 7 serviços, carreira (profissionais), contacto.
    return f'''<section class="hero dark"><div class="wrap"><div class="txt">
<span class="olho">Consultoria Estratégica de Capital Humano</span>
<h1 class="h-display">Pessoas com estratégia. Resultados com valor.</h1>
<p class="lead sub">Apoiamos as empresas a transformar a gestão de pessoas numa vantagem competitiva e os profissionais a dar o próximo passo na carreira.</p>
<div class="acts"><a class="btn btn-p" href="contacto.html">Agendar reunião</a><a class="btn btn-s" href="servicos.html">Conhecer os serviços</a></div></div>
<div class="copa"><div class="folhas">{crown()}</div><div class="foto">{PH_FOTO}</div></div></div></section>
{desafios()}
{arvore_servicos()}
{carreira()}
<section class="cta-f"><div class="wrap"><div class="cta-box dark"><div class="cta-t"><h2 class="h1">Dê o próximo passo com a Valor.G.</h2>
<p class="lead sub">Fale connosco e descubra como podemos apoiar a sua equipa ou a sua carreira.</p><div class="acts"><a class="btn btn-p" href="contacto.html">Fale connosco</a></div></div>
<ul class="cta-ct" aria-label="Contactos">
<li><a href="tel:{TEL_H}">{ic("phone")}<span><small>Telefone</small>{TEL}</span></a></li>
<li><a href="https://wa.me/{TEL_H[1:]}">{ic("whatsapp-logo")}<span><small>WhatsApp</small>{TEL}</span></a></li>
<li><a href="mailto:{EMAIL}">{ic("envelope-simple")}<span><small>Email</small>{EMAIL}</span></a></li></ul></div></div></section>'''

def _cartao(k, t, d, n):
    pilar, tit, res = DET[k]
    return (f'<article class="sv2" id="{k}"><span class="area">{t}</span><h4>{tit}</h4><p>{d}</p>'
            f'<p class="res">{ic("check-circle")}<span><b>Resultado:</b> {res}</span></p>'
            f'<a class="lk2" href="contacto.html?area={k}" aria-label="Pedir informação sobre {t}">Pedir informação</a></article>')
# Pedido da Gizela (21/12/2026): o recrutamento aparece por baixo do desenvolvimento de pessoas.
FILHO = {'recrutamento': 'desenvolvimento'}
def _ordem_pilar(pil):
    xs = [x for x in SERV if DET[x[0]][0] == pil]
    out = []
    for x in xs:
        if x[0] in FILHO: continue
        out.append(x)
        out += [y for y in xs if FILHO.get(y[0]) == x[0]]
    return out

def servicos():
    idx = '<span class="gt">Para empresas</span>'
    for n, pil in enumerate(PILARES):
        idx += f'<span class="pl"><span class="n">{n+1:02d}</span>{pil}</span>' + ''.join(
            f'<a class="sub-sv{" filho" if k in FILHO else ""}{" on" if (n == 0 and i == 0) else ""}" href="#{k}">{t}</a>'
            for i, (k, t, d) in enumerate(_ordem_pilar(pil)))
    idx += '<span class="gt">Para particulares</span>' + ''.join(f'<a href="#{k}">{t}</a>' for k, t, d in PART)
    emp = ''
    for n, pil in enumerate(PILARES):
        cards = ''.join(_cartao(k, t, d, 0) for k, t, d in _ordem_pilar(pil))
        emp += f'<div class="pilar"><h3><span class="n">{n+1:02d}</span>{pil}</h3><div class="cartoes">{cards}</div></div>'
    part = '<div class="cartoes">' + ''.join(_cartao(k, t, d, 0) for k, t, d in PART) + '</div>'
    return f'''<div class="intro"><div class="wrap"><p class="migalha"><a href="index.html">Início</a> / Serviços</p><h1 class="h-display">Serviços para Empresas</h1>
<p class="lead sub">Soluções isoladas ou integradas, para organizações de qualquer dimensão.</p></div></div>
{mosaico()}
{modelos()}
{PARA_QUEM}
<div class="wrap" style="padding-bottom:96px"><div class="svlay"><nav class="indice" aria-label="Serviços">{idx}</nav>
<div><div class="grupo-sv" id="empresas"><span class="olho">Para empresas</span><h2>Soluções que ligam as pessoas aos resultados do negócio</h2>
<p class="sub intro-g">Cada serviço parte de um diagnóstico da sua organização e termina com resultados que se medem.</p>{emp}</div>
<div class="grupo-sv" id="particulares"><span class="olho">Para particulares</span><h2>O seu próximo passo profissional, com quem conhece o mercado</h2>
<p class="sub intro-g">Acompanhamento individual, com o olhar de quem recruta e dirigiu equipas de RH.</p>{part}</div></div></div></div>
<section class="sand"><div class="wrap"><span class="olho">Como trabalhamos</span><h2 class="h1">Proximidade, rigor e resultados que se medem</h2>{passos_ic()}</div></section>
<section class="cta"><div class="wrap"><div><h2 class="h1">Não sabe por onde começar?</h2><p class="lead sub sem">Descreva a situação da sua organização e indicamos o caminho mais adequado. A primeira conversa é sem compromisso.</p></div><a class="btn btn-p" href="contacto.html">Fale connosco</a></div></section>'''

def sobre():
    # v3.0: topo com foto, apresentação (sectores com ícones), história, citação com foto, nome, valores em cor.
    # A metodologia fica só em Serviços; os números ficam só no Início.
    return f'''{topo_foto('<a href="index.html">Início</a> / Sobre nós', 'Sobre nós', 'A Valor.G é uma consultora de recursos humanos em Luanda que ajuda empresas a crescer através das pessoas e apoia profissionais na carreira.', F_EQUIPA)}
{APRESENTACAO}
<section><div class="wrap duas-c hist-h"><div class="hist-l"><h2 class="h1">A nossa história</h2><svg class="haste" aria-hidden="true" focusable="false"><path class="fio"/><g class="folhas"></g></svg></div><div class="historia">
<p>Acreditamos que, quando as pessoas crescem, as empresas crescem com elas.</p>
<p>Foi com esse propósito que criámos a Valor.G: para que mais organizações possam gerir as suas equipas com visão estratégica e para que mais profissionais encontrem apoio na construção da sua carreira.</p>
<p>Contamos com os 14 anos de experiência dos nossos profissionais em recursos humanos, nos sectores dos serviços, saúde, seguros, retalho e construção. Conhecemos os desafios de quem lidera e as ambições de quem quer crescer, e é dessa proximidade que nascem soluções à medida de cada cliente.</p>
<p>A nossa história está a começar. Queremos escrevê-la consigo.</p></div></div></section>
{CITACAO}
<section><div class="wrap duas-c" id="nome"><h2 class="h1">O significado do nome</h2><div>
<p class="lead">Valorizamos as pessoas para que elas gerem valor para o negócio.</p>
<p class="sub" style="margin-top:16px">O “G” representa o compromisso pessoal da fundadora, com cada projecto, e também a gestão e a gente que estão no centro de tudo o que fazemos.</p></div></div></section>
<section class="vl-s"><div class="wrap"><h2 class="h1">O que nos guia</h2>{VALORES_COR}</div></section>{CTA}'''

def erro(id_):
    return f'<p class="msg-erro" id="{id_}-erro" hidden>{ic("warning-circle")}<span></span></p>'
def campo(id_, lab, tipo='text', opc=False, dica='', ac='', extra='', ta=False, sel=None):
    d = f'<span class="dica" id="{id_}-dica">{dica}</span>' if dica else ''
    desc = ' '.join(x for x in [f'{id_}-dica' if dica else '', f'{id_}-erro'] if x)
    req = '' if opc else ' required'
    if ta:
        ctl = f'<textarea class="inp" id="{id_}" name="{id_}" aria-describedby="{desc}"{req}{extra}></textarea>'
    elif sel is not None:
        opts = ''.join((f'</optgroup><optgroup label="{v[1:]}">' if v.startswith('@') and v[1:] else ('</optgroup>' if v == '@' else f'<option value="{v}">{t}</option>')) for v, t in sel).replace('<option value="">Escolha uma área</option></optgroup>', '<option value="">Escolha uma área</option>', 1)
        ctl = f'<select class="inp" id="{id_}" name="{id_}" aria-describedby="{desc}"{req}>{opts}</select>'
    else:
        ctl = f'<input class="inp" id="{id_}" name="{id_}" type="{tipo}" autocomplete="{ac or "off"}" aria-describedby="{desc}"{req}{extra}>'
    o = ' <span class="opc">(opcional)</span>' if opc else ''
    return f'<div class="campo" data-campo="{id_}"><label for="{id_}">{lab}{o}</label>{d}{erro(id_)}{ctl}</div>'
def consent(id_, texto, opc=False):
    req = '' if opc else ' required'
    return (f'<div class="campo" data-campo="{id_}">{erro(id_)}<label class="cons"><input type="checkbox" id="{id_}" name="{id_}" aria-describedby="{id_}-erro"{req}>'
            f'<span>{texto}</span></label></div>')
RESUMO = '<div class="resumo" role="alert" tabindex="-1" hidden><h2></h2><ul></ul></div>'
HONEY = '<div class="campo-oculto" aria-hidden="true"><label for="website">Não preencher</label><input id="website" name="website" tabindex="-1" autocomplete="off"></div>'
CONS_E = 'Autorizo a Valor.G a tratar estes dados para responder a este pedido. Saiba como na <a href="privacidade.html">Política de privacidade</a>.'
CONS_C = 'Autorizo a Valor.G a tratar estes dados para analisar esta candidatura. Saiba como na <a href="privacidade.html">Política de privacidade</a>.'
CONS_C2 = '<span class="opc">(opcional)</span> Autorizo que a Valor.G guarde o meu CV durante <span class="ph">prazo a definir</span> para me contactar sobre oportunidades futuras.'
AREAS = [('', 'Escolha uma área')] + [('@Para empresas', '')] + [(k, t) for k, t, s in SERV] + [('@Para particulares', '')] + [(k, t) for k, t, s in PART] + [('@', ''), ('outro', 'Outro assunto ou ainda não sei')]
NOTA = '<p class="nota-demo">Nesta pré-visualização nada é enviado nem guardado.</p>'

def contacto():
    quem = ('<fieldset class="campo" data-campo="quem"><legend class="rot">Quem está a escrever?</legend>' + erro('quem') + '<div class="quem">'
            '<label class="op"><input type="radio" name="quem" value="empresa" required checked><span class="rad"></span>Sou uma empresa</label>'
            '<label class="op"><input type="radio" name="quem" value="particular"><span class="rad"></span>Sou particular</label></div>'
            '<p class="dica" id="dica-cand" hidden style="margin-top:12px">Orientação de carreira, currículo ou entrevistas. Se procura emprego e quer só enviar o CV, use a <a href="candidatos.html">página Candidatos</a>.</p></fieldset>')
    form = (f'<form class="form" id="f-contacto" novalidate data-tipo="pedido">{RESUMO}{quem}'
            + campo('nome', 'Nome', ac='name')
            + '<div class="dois-c">' + campo('email', 'Email', 'email', ac='email', dica='Por exemplo, nome@exemplo.com')
            + campo('telefone', 'Telefone', 'tel', opc=True, ac='tel', dica='Com indicativo, por exemplo +244') + '</div>'
            + f'<div id="bloco-empresa">{campo("empresa", "Empresa", ac="organization")}</div>'
            + campo('area', 'Área de interesse', sel=AREAS, dica='Se veio da página Serviços, já está escolhida; pode mudar')
            + campo('mensagem', 'Mensagem', ta=True) + consent('autoriza', CONS_E) + HONEY
            + f'<div class="enviar"><button class="btn btn-p" type="submit">Enviar pedido</button><span class="nota">Os campos sem “(opcional)” são obrigatórios.</span></div>{NOTA}</form>')
    ok = (f'<div class="form sucesso" id="ok-contacto" role="status" tabindex="-1" hidden><div class="ic">{ic_check()}</div><h2>Pedido enviado</h2>'
          '<p>Obrigado, <span data-nome></span>. Recebemos o seu pedido e vamos responder para <span data-email></span> em até 2 dias úteis.</p>'
          f'<p>Se for urgente, ligue para {TEL}.</p><div class="enviar"><a class="btn btn-s" href="index.html">Voltar ao início</a></div>{NOTA}</div>')
    cont = (f'<aside class="contactos"><h2>Outros contactos</h2><dl><dt>Email</dt><dd><a href="mailto:{EMAIL}">{EMAIL}</a></dd>'
            f'<dt>Telefone e WhatsApp</dt><dd><a href="tel:{TEL_H}">{TEL}</a> · <a href="https://wa.me/{TEL_H[1:]}">WhatsApp</a></dd>'
            f'<dt>Morada</dt><dd>{MORADA}</dd><dt>Horário</dt><dd><span class="ph">horário a definir</span></dd></dl></aside>')
    return f'''<div class="faixa">{F_CONVERSA}</div><div class="intro"><div class="wrap"><p class="migalha"><a href="index.html">Início</a> / Contactos</p><h1 class="h-display">Contactos</h1>
<p class="lead sub">Conte-nos o seu desafio, em nome de uma empresa ou a título pessoal. A primeira conversa é <strong>sem compromisso</strong>.</p></div></div>
<div class="wrap" style="padding-bottom:112px"><div class="flay"><div>{form}{ok}</div>{cont}</div></div>'''

def ic_check():
    return '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 12.5l4.5 4.5L19 7.5" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg>'

def candidatos():
    form = (f'<form class="form" id="f-cand" novalidate data-tipo="candidatura">{RESUMO}'
            + campo('nome', 'Nome', ac='name')
            + '<div class="dois-c">' + campo('email', 'Email', 'email', ac='email', dica='Por exemplo, nome@exemplo.com')
            + campo('telefone', 'Telefone', 'tel', opc=True, ac='tel', dica='Com indicativo, por exemplo +244') + '</div>'
            + campo('areaprof', 'Área profissional', dica='Por exemplo: contabilidade, enfermagem, vendas')
            + f'<div class="campo" data-campo="cv"><span class="rot" id="cv-rot">CV</span><span class="dica" id="cv-dica">PDF ou Word, até 5 MB</span>{erro("cv")}'
            f'<label class="anexo">{ic("upload-simple")}<span id="cv-txt"><b>Carregar CV</b> ou arraste o ficheiro para aqui</span>'
            '<input type="file" id="cv" name="cv" accept=".pdf,.doc,.docx,application/pdf,application/msword,application/vnd.openxmlformats-officedocument.wordprocessingml.document" aria-labelledby="cv-rot" aria-describedby="cv-dica cv-erro" required></label></div>'
            + campo('mensagem', 'Mensagem', opc=True, ta=True) + consent('autoriza', CONS_C) + HONEY
            + f'<div class="enviar"><button class="btn btn-p" type="submit">Enviar candidatura</button><span class="nota">Os campos sem “(opcional)” são obrigatórios.</span></div>{NOTA}</form>')
    ok = (f'<div class="form sucesso" id="ok-cand" role="status" tabindex="-1" hidden><div class="ic">{ic_check()}</div><h2>Obrigado, <span data-nome></span></h2>'
          '<p>Recebemos a sua candidatura e vamos analisá-la. Se houver uma vaga adequada ao seu perfil, contactamos por email ou telefone.</p>'
          f'<div class="enviar"><a class="btn btn-s" href="index.html">Voltar ao início</a></div>{NOTA}</div>')
    passos = passos_ic([('identification-badge', 'Envio do currículo', 'Em PDF ou Word, actualizado.'),
                        ('magnifying-glass', 'Análise do perfil', 'Experiência e competências.'),
                        ('phone', 'Contacto', 'Quando existir uma vaga adequada.')])
    return f'''{topo_foto('<a href="index.html">Início</a> / Candidatos', 'A sua próxima oportunidade começa aqui.', 'Envie a sua candidatura espontânea à Valor.G.', F_APERTO(True), '<div class="acts"><a class="btn btn-p" href="#candidatura">Enviar candidatura</a></div>')}
<section><div class="wrap"><h2 class="h1">Processo de candidatura</h2>{passos}
<h2 class="h1" style="margin-top:80px">Oportunidades de carreira</h2><p class="lead sub" style="margin-top:14px;max-width:40em">Acompanhe as nossas vagas nesta página. Se não encontrar a ideal para o seu perfil, envie-nos uma candidatura espontânea.</p>
<div class="vazio">{LEAF_G}<div><h3 class="h3">De momento não há vagas publicadas</h3><p class="sub" style="margin-top:6px"><a href="#candidatura">Enviar uma candidatura espontânea</a></p></div></div></div></section>
<section class="sand" id="candidatura"><div class="wrap"><div class="flay"><div><h2 class="h1" style="margin-bottom:8px">Enviar candidatura</h2>{form}{ok}</div>
<aside class="contactos prep" style="padding-top:64px"><h2>Prepare a sua candidatura</h2><ul class="prep-l">
<li>{ic("check-circle")}<span>Confirme que o seu CV está actualizado, com os seus contactos e a experiência mais recente.</span></li>
<li>{ic("check-circle")}<span>Envie-o em PDF ou Word.</span></li>
<li>{ic("check-circle")}<span>Tratamos a sua candidatura com confidencialidade.</span></li></ul>
<p class="sub" style="margin-top:20px">Quer valorizar o seu CV ou preparar-se para uma entrevista? Conheça os nossos <a href="servicos.html#particulares">Serviços para profissionais</a>.</p></aside></div></div></section>'''

def privacidade():
    return f'''<div class="intro"><div class="wrap"><p class="migalha"><a href="index.html">Início</a> / Política de privacidade</p><h1 class="h-display">Política de privacidade</h1>
<p class="lead sub">Esta página vai explicar como a Valor.G trata os dados de quem pede informação e de quem envia candidaturas.</p></div></div>
<div class="wrap texto" style="padding-bottom:112px"><p><span class="ph">Texto a preparar com um jurista</span>, de acordo com a Lei n.º 22/11 de Protecção de Dados Pessoais de Angola. Vai indicar quem é responsável pelos dados, para que servem, durante quanto tempo se guardam, quem os vê e como pedir para os ver, corrigir ou apagar.</p>
<p>Enquanto isso, qualquer pedido sobre dados pessoais pode ser enviado para <a href="mailto:{EMAIL}">{EMAIL}</a>.</p></div>'''

PAGES = [('index', 'Consultoria de RH em Luanda para empresas e particulares | Valor.G', 'Consultora de recursos humanos em Luanda: recrutamento e selecção, estratégia de RH e processamento salarial para empresas; orientação de carreira, CV e entrevistas para particulares.', home, None, None),
         ('servicos', 'Serviços de RH, recrutamento e orientação de carreira | Valor.G', 'Serviços de recursos humanos em Angola: estratégia de RH, recrutamento e selecção, formação, compensação, processamento salarial, orientação de carreira, revisão de currículo e preparação para entrevistas.', servicos, 'servicos', [('Serviços', SITE + '/servicos/')]),
         ('sobre', 'Sobre nós: quem somos e a nossa história | Valor.G', 'A Valor.G Consultoria leva às empresas e aos profissionais 14 anos de experiência em recursos humanos, nos sectores dos serviços, saúde, seguros, retalho e construção.', sobre, 'sobre', [('Sobre nós', SITE + '/sobre/')]),
         ('candidatos', 'Enviar CV e vagas de emprego em Luanda | Valor.G', 'Procura emprego em Angola? Envie o seu CV à Valor.G Consultoria e veja as vagas publicadas. Contactamos quando houver uma oportunidade para o seu perfil.', candidatos, 'candidatos', [('Candidatos', SITE + '/candidatos/')]),
         ('contacto', 'Contactos: consultoria de RH em Talatona | Valor.G', 'Fale com a Valor.G Consultoria em Talatona, Luanda: +244 966 424 185 ou geral@valorg.ao. A primeira conversa é sem compromisso; respondemos em até 2 dias úteis.', contacto, 'contacto', [('Contactos', SITE + '/contacto/')]),
         ('privacidade', 'Política de privacidade | Valor.G Consultoria', 'Como a Valor.G Consultoria trata os dados pessoais de quem pede informação e de quem envia candidaturas.', privacidade, None, [('Política de privacidade', SITE + '/privacidade/')])]

HTACCESS = r'''# Valor.G — Apache (cPanel Host2Africa)
Options -Indexes
DirectoryIndex index.html index.php
RewriteEngine On
RewriteCond %{HTTPS} !=on
RewriteRule ^ https://%{HTTP_HOST}%{REQUEST_URI} [L,R=301]
RewriteCond %{HTTP_HOST} ^www\.valorg\.ao$ [NC]
RewriteRule ^ https://valorg.ao%{REQUEST_URI} [L,R=301]
ErrorDocument 404 /404.html
<IfModule mod_headers.c>
  Header always set X-Content-Type-Options "nosniff"
  Header always set Referrer-Policy "strict-origin-when-cross-origin"
  Header always set X-Frame-Options "SAMEORIGIN"
  Header always set Permissions-Policy "camera=(), microphone=(), geolocation=()"
  Header always set Content-Security-Policy "default-src 'self'; img-src 'self' data:; style-src 'self' 'unsafe-inline'; script-src 'self'; font-src 'self'; form-action 'self'; frame-ancestors 'self'; base-uri 'self'"
  ROBOTS_HEADER
  <FilesMatch "\.html$">
    Header set Cache-Control "no-cache"
  </FilesMatch>
  <FilesMatch "\.(css|js|svg|png|ico|ttf|woff2|webp)$">
    Header set Cache-Control "public, max-age=604800"
  </FilesMatch>
</IfModule>
<IfModule mod_deflate.c>
  AddOutputFilterByType DEFLATE text/html text/css application/javascript image/svg+xml application/json
</IfModule>
AddType font/woff2 .woff2
'''

def nao_encontrada():
    return f'''<div class="intro"><div class="wrap"><h1 class="h-display">Página não encontrada</h1>
<p class="lead sub">O endereço pode ter mudado. Volte ao início ou veja os serviços.</p><div class="acts"><a class="btn btn-p" href="/">Ir para o início</a><a class="btn btn-s" href="/servicos/">Ver serviços</a></div></div></div><div style="height:80px"></div>'''

if __name__ == '__main__':
    for slug, t, d, f, cur, crumbs in PAGES:
        dest = OUT / 'index.html' if slug == 'index' else OUT / slug / 'index.html'
        dest.parent.mkdir(exist_ok=True)
        dest.write_text(limpa(doc(t, d, f(), cur, slug, crumbs)))
    h = limpa(doc('Página não encontrada | Valor.G Consultoria', 'Esta página não existe.', nao_encontrada(), None, 'index', None))
    h = h.replace('<meta name="robots" content="index,follow">', '<meta name="robots" content="noindex">')
    h = re.sub(r'<link rel="canonical"[^>]*>', '', h); h = re.sub(r'<script type="application/ld\+json">.*?</script>', '', h, flags=re.S)
    (OUT / '404.html').write_text(h)
    import painel
    (OUT / 'painel').mkdir(exist_ok=True)
    (OUT / 'painel' / 'index.html').write_text(limpa(painel.page(LOGO, ic)))
    pub = [sl for sl, *_ in PAGES]
    (OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        ''.join(f'  <url><loc>{url(sl)}</loc><lastmod>2026-12-20</lastmod></url>\n' for sl in pub) + '</urlset>\n')
    (OUT / 'robots.txt').write_text(('User-agent: *\nDisallow: /painel/\nDisallow: /api/\n' if LANCADO else
        '# Antes do lançamento: não indexar. No lançamento troca por "Disallow: /painel/" e "Disallow: /api/".\nUser-agent: *\nDisallow: /\n')
        + f'\nSitemap: {SITE}/sitemap.xml\n')
    (OUT / '.htaccess').write_text(HTACCESS.replace('ROBOTS_HEADER', '' if LANCADO else 'Header always set X-Robots-Tag "noindex, nofollow"'))
    for old in ['servicos.html', 'sobre.html', 'candidatos.html', 'contacto.html', 'privacidade.html', 'painel.html']:
        (OUT / old).unlink(missing_ok=True)
    print('ok', sorted(str(p.relative_to(OUT)) for p in OUT.rglob('*') if p.is_file() and 'fonts' not in str(p)))
