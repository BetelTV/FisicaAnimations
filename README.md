# Física em Movimento

Animações em **Python (Manim)** e simuladores interativos para as aulas de Física do Ensino Médio, criadas por **Prof. Matheus Fagioli** a partir das apresentações em PowerPoint que ele usa em sala.

🌐 Site: `https://beteltv.github.io/FisicaAnimations/` (depois de ativar o GitHub Pages)

## Estrutura

```
manim/                         ← código Python das animações (uma pasta por tema)
  matematica_instrumental/
    ciclo_trigonometrico.py
    grandezas_escalares_vetoriais.py
    triangulos_retangulos.py
  medidas_fisicas/
    medicoes_cientificas.py
    sistema_internacional.py
  cinematica_vetorial/
    lancamento_obliquo.py
docs/                          ← site publicado no GitHub Pages
  index.html                   ← catálogo (gerado por tools/gerar_catalogo.py)
  medidas-fisicas/             ← simuladores de cada aula
  cinematica-vetorial/
  videos/                      ← vídeos gerados pelo Manim
tools/
  aulas.json                   ← lista de temas/aulas e quais estão prontas
  gerar_catalogo.py            ← recria o docs/index.html
```

## Como gerar um vídeo (no Windows)

1. Instale o Python 3.12 e o MiKTeX (para as fórmulas em LaTeX).
2. No terminal, dentro da pasta do repositório:
   ```
   pip install -r requirements.txt
   manim -qh manim/cinematica_vetorial/lancamento_obliquo.py LancamentoObliquo
   ```
   - `-ql` → rápido, baixa qualidade (para testar)
   - `-qh` → 1080p (para projetar em sala)
3. O vídeo sai em `media/videos/...`. Copie para `docs/videos/` e faça o commit.

## Publicar no GitHub Pages

*Settings → Pages → Source: Deploy from a branch → Branch: `main` / pasta `/docs`.*

## Aulas prontas

| Tema | Aula | Vídeo | Simulador |
|---|---|---|---|
| Medidas Físicas | Medições Científicas (algarismos significativos, incerteza, ordem de grandeza) | ✅ | ✅ régua virtual com lupa + calculadora de O.G. |
| Medidas Físicas | Sistema Internacional (SI) — com os prefixos de 2022 | ✅ | ✅ conversor de prefixos + jogo "certo ou errado" |
| Matemática Instrumental | Grandezas Escalares e Vetoriais | ✅ | ✅ dois vetores arrastáveis, quadro de vetores, jogo escalar × vetorial |
| Matemática Instrumental | Triângulos Retângulos (45°, 30°–60°, 3/4/5) | ✅ | ✅ explorador, desafio com x e y, plano inclinado |
| Matemática Instrumental | Ciclo Trigonométrico (sen, cos, tg, sec, cotg, cossec) | ✅ | ✅ ciclo arrastável, ângulos notáveis, gráficos de sen e cos |
| Cinemática Vetorial | Lançamento Oblíquo | ✅ | ✅ |

## Marcar uma aula nova como pronta

1. Adicione a linha em `tools/aulas.json` → `"prontas"`.
2. Rode `python tools/gerar_catalogo.py`.
