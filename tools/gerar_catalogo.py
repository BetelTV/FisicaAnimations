"""Gera docs/index.html a partir de tools/aulas.json.

Para marcar uma aula como pronta, adicione em "prontas":  "Nome da aula": "pasta/arquivo.html"
e rode:  python tools/gerar_catalogo.py
"""
import html, json, pathlib

RAIZ = pathlib.Path(__file__).resolve().parent.parent
dados = json.loads((RAIZ / "tools" / "aulas.json").read_text(encoding="utf-8"))
temas, prontas = dados["temas"], dados["prontas"]
total = sum(len(t["aulas"]) for t in temas)

cards = []
for t in temas:
    tem_pronta = any(a in prontas for a in t["aulas"])
    itens = []
    for a in t["aulas"]:
        if a in prontas:
            itens.append(f'<li class="ok"><a href="{prontas[a]}">{html.escape(a)}</a><span class="badge">pronto</span></li>')
        else:
            itens.append(f"<li>{html.escape(a)}</li>")
    feitas = sum(a in prontas for a in t["aulas"])
    cont = f'{feitas}/{len(t["aulas"])}' if feitas else str(len(t["aulas"]))
    cards.append(f'<details class="topic"{" open" if tem_pronta else ""}><summary><span>{html.escape(t["tema"])}</span>'
                 f'<span class="n">{cont}</span></summary><ul>{"".join(itens)}</ul></details>')

pagina = f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Física em Movimento — Animações e Simuladores</title>
<style>
  :root{{--bg:#0f1724;--panel:#162133;--line:#26344c;--txt:#e6edf7;--muted:#93a3bb;--accent:#ffd166}}
  *{{box-sizing:border-box}}
  body{{margin:0;background:var(--bg);color:var(--txt);font-family:system-ui,-apple-system,"Segoe UI",Roboto,sans-serif}}
  .wrap{{max-width:1100px;margin:0 auto;padding:32px 24px 60px}}
  h1{{font-size:34px;margin:0 0 6px}}
  p.lead{{color:var(--muted);margin:0 0 26px;max-width:720px;line-height:1.5}}
  .stats{{display:flex;gap:14px;margin-bottom:26px;flex-wrap:wrap}}
  .stat{{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:10px 16px}}
  .stat b{{font-size:22px;color:var(--accent);display:block}}
  .stat span{{font-size:13px;color:var(--muted)}}
  .grid{{columns:3 300px;column-gap:16px}}
  .topic{{break-inside:avoid;background:var(--panel);border:1px solid var(--line);border-radius:10px;margin:0 0 16px;padding:0}}
  summary{{cursor:pointer;list-style:none;display:flex;justify-content:space-between;padding:12px 16px;font-weight:600}}
  summary::-webkit-details-marker{{display:none}}
  summary .n{{color:var(--muted);font-weight:400;font-size:14px}}
  ul{{margin:0;padding:0 16px 12px 32px;font-size:14px;color:var(--muted)}}
  li{{margin:5px 0}}
  li.ok{{color:var(--txt)}}
  li.ok a{{color:var(--txt);font-weight:600}}
  .badge{{margin-left:8px;font-size:11px;background:var(--accent);color:#1a1a1a;border-radius:999px;padding:1px 8px;font-weight:600}}
  footer{{color:var(--muted);font-size:13px;margin-top:30px}}
</style>
</head>
<body>
<div class="wrap">
  <h1>Física em Movimento</h1>
  <p class="lead">Animações em Python (Manim) e simuladores interativos para as aulas de Física do Ensino Médio. Cada aula traz um vídeo para projetar em sala e um simulador para os alunos explorarem.</p>
  <div class="stats">
    <div class="stat"><b>{len(temas)}</b><span>temas</span></div>
    <div class="stat"><b>{total}</b><span>aulas planejadas</span></div>
    <div class="stat"><b>{len(prontas)}</b><span>prontas</span></div>
  </div>
  <div class="grid">
    {"".join(cards)}
  </div>
  <footer>Prof. Matheus Fagioli · Ciências da Natureza · Rede Estadual de São Paulo</footer>
</div>
</body>
</html>'''
(RAIZ / "docs" / "index.html").write_text(pagina, encoding="utf-8")
print(f"Catálogo gerado: {len(prontas)} de {total} aulas prontas.")
