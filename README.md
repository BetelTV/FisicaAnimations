# Física em Movimento

Animações em **Python (Manim)** e simuladores interativos para as aulas de Física do Ensino Médio, criadas por **Prof. Matheus Fagioli** a partir das apresentações em PowerPoint que ele usa em sala.

🌐 Site: `https://beteltv.github.io/FisicaAnimations/` (depois de ativar o GitHub Pages)

## Estrutura

```
manim/                      ← código Python das animações (uma pasta por tema)
  cinematica_vetorial/
    lancamento_obliquo.py
docs/                       ← site publicado no GitHub Pages
  index.html                ← catálogo de todos os temas
  cinematica-vetorial/
    lancamento-obliquo.html ← simulador interativo + vídeo
  videos/
    lancamento-obliquo.mp4  ← vídeo gerado pelo Manim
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
| Cinemática Vetorial | Lançamento Oblíquo | ✅ | ✅ |
