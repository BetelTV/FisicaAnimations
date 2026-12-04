"""
Utilidades comuns das animações.

Ritmo
-----
Todas as cenas herdam de `Ritmo`, que deixa as animações mais lentas e
acrescenta uma pausa curta depois de cada passo, para dar tempo de ler.
Ajuste pelo terminal, sem mexer no código:

    RITMO=1.6 PAUSA=0.6 manim -qh arquivo.py Cena     (padrão)
    RITMO=1   PAUSA=0   manim -ql arquivo.py Cena     (rápido, para testar)

Verificador de sobreposição
---------------------------
Com CHECAR=1, a cena verifica a tela a cada 0,25 s e grava em
`checagem/<Cena>.txt` todo texto que:
  - encosta em outro texto;
  - fica em cima de uma linha/seta/contorno da animação;
  - sai da tela.

    CHECAR=1 RITMO=1 PAUSA=0 manim -ql arquivo.py Cena
"""
from manim import *
from manim.animation.animation import prepare_animation
import numpy as np
import os
import pathlib

FATOR = float(os.environ.get("RITMO", 1.6))
PAUSA = float(os.environ.get("PAUSA", 0.6))
CHECAR = os.environ.get("CHECAR") == "1"

TIPOS_TEXTO = (Text, MarkupText, SingleStringMathTex, Paragraph)


def _e_texto(m):
    return isinstance(m, TIPOS_TEXTO)


def _nome(m):
    if isinstance(m, (Text, MarkupText)):
        return "Text«" + m.text.replace("\n", " ")[:40] + "»"
    if isinstance(m, SingleStringMathTex):
        return "Tex«" + m.get_tex_string()[:40] + "»"
    return type(m).__name__


def _opacidade(m):
    vals = []
    for s in m.family_members_with_points():
        try:
            vals.append(max(s.get_fill_opacity(), s.get_stroke_opacity() if s.get_stroke_width() > 0 else 0))
        except Exception:
            vals.append(1)
    return max(vals) if vals else 0


def _bbox(m, encolher=0.0):
    c = m.get_center()
    w, h = m.width * (1 - encolher), m.height * (1 - encolher)
    return c[0] - w / 2, c[1] - h / 2, c[0] + w / 2, c[1] + h / 2


def _inter(a, b):
    w = min(a[2], b[2]) - max(a[0], b[0])
    h = min(a[3], b[3]) - max(a[1], b[1])
    return max(0, w) * max(0, h)


class Ritmo:
    """Mixin: ritmo mais lento + verificação automática de sobreposições."""

    PULAR_CHECAGEM = ()   # nomes de classes de mobjects que podem ficar sob textos (fundos)

    # ---------- ritmo ----------
    def play(self, *anims, **kw):
        # Scene.wait() chama play(Wait(...)) por dentro: esperas passam direto, sem escala nem pausa extra
        if len(anims) == 1 and isinstance(anims[0], Wait):
            return super().play(*anims, **kw)
        if "run_time" in kw:
            rt = kw["run_time"]
        else:
            anims = [prepare_animation(a) for a in anims]
            rt = max([a.run_time for a in anims] or [1.0])
        kw["run_time"] = rt * FATOR
        super().play(*anims, **kw)
        if PAUSA > 0:
            super().wait(PAUSA)

    def wait(self, duration=1.0, *a, **kw):
        super().wait(duration * FATOR, *a, **kw)

    # ---------- verificador ----------
    def setup(self):
        super().setup()
        if CHECAR:
            self._ocorr = {}
            self._t_ult = -1.0
            self.add_updater(self._checar_updater)

    def _checar_updater(self, dt):
        t = self.renderer.time
        if t - self._t_ult < 0.25:
            return
        self._t_ult = t
        self._checar(t)

    def _coletar(self):
        textos, geo, cheios = [], [], []

        def visita(m):
            if _e_texto(m):
                textos.append(m)
                return
            if isinstance(m, VMobject) and len(m.points) > 0 and type(m).__name__ not in self.PULAR_CHECAGEM:
                if m.get_stroke_width() > 0.5 and m.get_stroke_opacity() > 0.2:
                    geo.append(m)
                elif m.get_fill_opacity() > 0.5 and m.width * m.height < 6:
                    cheios.append(m)
            for s in m.submobjects:
                visita(s)

        for m in self.mobjects:
            visita(m)
        textos = [t for t in textos if _opacidade(t) > 0.3 and t.width > 0.02]
        return textos, geo, cheios

    def _registrar(self, chave, t):
        o = self._ocorr.setdefault(chave, [t, t, 0])
        o[1] = t
        o[2] += 1

    def _checar(self, t):
        textos, geo, cheios = self._coletar()
        caixas = [_bbox(x) for x in textos]
        # texto x texto
        for i in range(len(textos)):
            for j in range(i + 1, len(textos)):
                a, b = caixas[i], caixas[j]
                area = _inter(a, b)
                menor = min((a[2] - a[0]) * (a[3] - a[1]), (b[2] - b[0]) * (b[3] - b[1]))
                if area > 0.12 * menor and area > 0.01:
                    self._registrar(("TEXTO×TEXTO", _nome(textos[i]), _nome(textos[j])), t)
        # texto x linha da animação
        for x, cx in zip(textos, [_bbox(x, 0.2) for x in textos]):
            for g in geo:
                if g in x.get_family():
                    continue
                gb = _bbox(g)
                if _inter(cx, gb) <= 0:
                    continue
                # decoração do próprio texto (moldura em volta, risco ou X no meio): ignorar
                tb = _bbox(x)
                gc = ((gb[0] + gb[2]) / 2, (gb[1] + gb[3]) / 2)
                if gb[0] <= tb[0] + 0.02 and gb[2] >= tb[2] - 0.02 and gb[1] <= tb[1] + 0.02 and gb[3] >= tb[3] - 0.02:
                    continue
                tcx, tcy = (tb[0] + tb[2]) / 2, (tb[1] + tb[3]) / 2
                if abs(gc[0] - tcx) < (tb[2] - tb[0]) / 3 and abs(gc[1] - tcy) < (tb[3] - tb[1]) / 2 and (gb[3] - gb[1]) < (tb[3] - tb[1]) * 1.3:
                    continue
                try:
                    pts = np.array([g.point_from_proportion(p) for p in np.linspace(0, 1, 40)])
                except Exception:
                    pts = g.get_anchors()
                dentro = ((pts[:, 0] > cx[0]) & (pts[:, 0] < cx[2]) & (pts[:, 1] > cx[1]) & (pts[:, 1] < cx[3])).sum()
                if dentro >= 2:
                    self._registrar(("TEXTO×DESENHO", _nome(x), type(g).__name__), t)
        # texto x objeto pintado (bola, bloco, termômetro...)
        for x, cx in zip(textos, caixas):
            area_t = (cx[2] - cx[0]) * (cx[3] - cx[1])
            for c in cheios:
                if c in x.get_family():
                    continue
                cb = _bbox(c)
                tcx, tcy = (cx[0] + cx[2]) / 2, (cx[1] + cx[3]) / 2
                if cb[0] < tcx < cb[2] and cb[1] < tcy < cb[3] and (cb[2] - cb[0]) > (cx[2] - cx[0]):
                    continue   # fundo/cartão atrás do texto
                if _inter(cx, cb) > 0.15 * area_t:
                    self._registrar(("TEXTO×OBJETO", _nome(x), type(c).__name__), t)
        # fora da tela
        fr = getattr(self.camera, "frame", None)
        if fr is not None and abs(fr.width - config.frame_width) > 0.01:
            return
        W, H = config.frame_width / 2, config.frame_height / 2
        for x, b in zip(textos, caixas):
            if b[0] < -W + 0.05 or b[2] > W - 0.05 or b[1] < -H + 0.05 or b[3] > H - 0.05:
                self._registrar(("FORA DA TELA", _nome(x), ""), t)

    def tear_down(self):
        super().tear_down()
        if CHECAR:
            pasta = pathlib.Path("checagem")
            pasta.mkdir(exist_ok=True)
            linhas = []
            for (tipo, a, b), (t0, t1, n) in sorted(self._ocorr.items(), key=lambda kv: kv[1][0]):
                dur = n * 0.25
                linhas.append(f"{t0:6.1f}s–{t1:6.1f}s ({dur:4.1f}s)  {tipo:14s} {a}  |  {b}")
            (pasta / f"{type(self).__name__}.txt").write_text("\n".join(linhas) or "OK — nenhuma sobreposição", encoding="utf-8")
