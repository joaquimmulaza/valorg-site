# valorg.ao — site da Valor.G Consultoria

- `public/` é o site publicado (HTML, CSS e JS estáticos). O cPanel copia-o para `public_html` em cada Deploy (ver `.cpanel.yml`).
- `fonte/build.py` gera `public/` a partir do manual de UI e UX. Ícones Phosphor (MIT); letras Playfair Display e Manrope (OFL).
- Até ao lançamento o site está com `noindex` e `robots.txt` com `Disallow: /`. No lançamento: `LANCADO = True` em `fonte/build.py`, gerar e fazer Deploy.

## Publicar uma actualização
1. Fazer push para `main` neste repositório.
2. cPanel > Git Version Control > Manage > Pull or Deploy > **Update from Remote** e depois **Deploy HEAD Commit**.

Nada de palavras-passe, chaves ou dados pessoais neste repositório.
