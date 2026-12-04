"""
Ciclo Trigonométrico — seno, cosseno, tangente, secante, cotangente e cossecante
Baseada na aula "Ciclo Trigonométrico" (Matemática Instrumental).

Renderizar:
    manim -qh manim/matematica_instrumental/ciclo_trigonometrico.py CicloTrigonometrico
"""
from manim import *
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from comum import Ritmo
import numpy as np

FUNDO = "#0f1724"
C_SEN = "#83c167"     # verde
C_COS = "#58c4dd"     # azul claro
C_TG = "#f4a261"      # laranja
C_SEC = "#fc6255"     # vermelho
C_COTG = "#e07be0"    # magenta
C_COSSEC = "#6c8cff"  # azul
AMARELO = "#ffd166"

# macros em português
TEX = TexTemplate()
TEX.add_to_preamble(r"""
\DeclareMathOperator{\sen}{sen}
\DeclareMathOperator{\tg}{tg}
\DeclareMathOperator{\cotg}{cotg}
\DeclareMathOperator{\cossec}{cossec}
""")


def M(s, **kw):
    return MathTex(s, tex_template=TEX, **kw)


CENTRO = np.array([-3.7, -0.55, 0])
R = 2.35


def ponto(a):
    return CENTRO + R * np.array([np.cos(a), np.sin(a), 0])


class CicloTrigonometrico(Ritmo, Scene):
    def construct(self):
        self.camera.background_color = FUNDO

        # ---------------- 1. Perguntas iniciais ----------------
        titulo = Text("Ciclo Trigonométrico", font_size=50, weight=BOLD)
        self.play(Write(titulo))
        self.wait(0.6)
        self.play(titulo.animate.scale(0.55).to_edge(UP, buff=0.3))

        perguntas = VGroup(
            M(r"\sen^2\alpha + \cos^2\alpha = \ ?"),
            M(r"\tg^2\alpha = 1 + \sec^2\alpha \ ?"),
            M(r"\sec^2\alpha = 1 + \tg^2\alpha \ ?"),
            M(r"\sec\alpha = \frac{1}{?} \qquad \cossec\alpha = \frac{1}{?}"),
        ).arrange(DOWN, buff=0.45).scale(1.05)
        for p in perguntas:
            self.play(FadeIn(p, shift=UP * 0.2), run_time=0.7)
        provoca = Text("Dá para descobrir tudo com só duas ideias:", font_size=26,
                       color=AMARELO).to_edge(DOWN, buff=1.1)
        ideias = Text("Teorema de Pitágoras  +  Semelhança de triângulos", font_size=30,
                      weight=BOLD).next_to(provoca, DOWN, buff=0.2)
        self.play(FadeIn(provoca))
        self.play(Write(ideias))
        self.wait(1.5)
        self.play(FadeOut(perguntas), FadeOut(provoca), FadeOut(ideias))

        # ---------------- 2. Ferramentas ----------------
        tri = Polygon([-5.5, -1.5, 0], [-2.0, -1.5, 0], [-2.0, 0.8, 0], color=WHITE)
        ang_r = RightAngle(Line([-2.0, -1.5, 0], [-5.5, -1.5, 0]), Line([-2.0, -1.5, 0], [-2.0, 0.8, 0]),
                           length=0.25, color=WHITE)
        la = M("a").move_to([-4.0, -0.15, 0])
        lb = M("b").move_to([-1.7, -0.35, 0])
        lc = M("c").move_to([-3.75, -1.85, 0])
        pit = M(r"a^2 = b^2 + c^2", font_size=44).move_to([-3.6, 1.8, 0])
        lab_pit = Text("Pitágoras", font_size=24, color=GREY_B).next_to(pit, UP, buff=0.15)

        t_peq = Polygon([0.8, -1.5, 0], [2.6, -1.5, 0], [2.6, -0.3, 0], color=C_COS)
        t_gr = Polygon([0.8, -1.5, 0], [5.6, -1.5, 0], [5.6, 1.7, 0], color=AMARELO)
        sem = M(r"\frac{a}{A} = \frac{b}{B} = \frac{c}{C}", font_size=44).move_to([3.3, 2.2, 0])
        lab_sem = Text("Semelhança: mesmos ângulos → lados proporcionais", font_size=22,
                       color=GREY_B).move_to([0, -2.45, 0])
        self.play(Create(tri), Create(ang_r), Write(la), Write(lb), Write(lc))
        self.play(FadeIn(lab_pit), Write(pit))
        self.play(Create(t_gr), Create(t_peq))
        self.play(Write(sem), FadeIn(lab_sem))
        self.wait(1.5)
        self.play(FadeOut(VGroup(tri, ang_r, la, lb, lc, pit, lab_pit, t_peq, t_gr, sem, lab_sem)))

        # ---------------- 3. O ciclo: seno e cosseno ----------------
        alfa = ValueTracker(40 * DEGREES)
        eixo_x = Arrow(CENTRO + LEFT * (R + 0.5), CENTRO + RIGHT * (R + 1.3), buff=0, color=GREY_B, stroke_width=2,
                       max_tip_length_to_length_ratio=0.03)
        eixo_y = Arrow(CENTRO + DOWN * (R + 0.4), CENTRO + UP * (R + 1.2), buff=0, color=GREY_B, stroke_width=2,
                       max_tip_length_to_length_ratio=0.03)
        circ = Circle(radius=R, color=WHITE, stroke_width=2.5).move_to(CENTRO)
        circ.set_fill("#1a2638", opacity=0.6)
        lab_cos_eixo = M(r"\cos", color=C_COS, font_size=30).next_to(eixo_x.get_end(), DOWN, buff=0.1)
        lab_sen_eixo = M(r"\sen", color=C_SEN, font_size=30).next_to(eixo_y.get_end(), LEFT, buff=0.1)
        raio_txt = Text("raio = 1", font_size=22, color=GREY_B).next_to(circ, DOWN, buff=0.15)
        self.play(Create(circ), GrowArrow(eixo_x), GrowArrow(eixo_y), FadeIn(raio_txt))
        self.play(Write(lab_cos_eixo), Write(lab_sen_eixo))

        def a():
            return alfa.get_value()

        raio = always_redraw(lambda: Line(CENTRO, ponto(a()), color=WHITE, stroke_width=4))
        P = always_redraw(lambda: Dot(ponto(a()), color=AMARELO, radius=0.08))
        arco = always_redraw(lambda: Angle(Line(CENTRO, CENTRO + RIGHT), Line(CENTRO, ponto(a())),
                                           radius=0.5, color=AMARELO))
        lab_a = always_redraw(lambda: M(r"\alpha", color=AMARELO, font_size=32).move_to(
            CENTRO + 0.78 * np.array([np.cos(a() / 2), np.sin(a() / 2), 0])))
        seg_cos = always_redraw(lambda: Line(CENTRO, CENTRO + RIGHT * R * np.cos(a()), color=C_COS, stroke_width=7))
        seg_sen = always_redraw(lambda: Line(CENTRO + RIGHT * R * np.cos(a()), ponto(a()), color=C_SEN, stroke_width=7))
        proj_sen = always_redraw(lambda: DashedLine(ponto(a()), CENTRO + UP * R * np.sin(a()), color=C_SEN,
                                                    stroke_width=2))
        seg_sen_eixo = always_redraw(lambda: Line(CENTRO, CENTRO + UP * R * np.sin(a()), color=C_SEN, stroke_width=5))

        self.play(Create(raio), FadeIn(P), Create(arco), Write(lab_a))
        lab_1 = M("1", font_size=32).move_to(CENTRO + 0.55 * R * np.array([np.cos(40 * DEGREES), np.sin(40 * DEGREES), 0]) + UL * 0.25)
        self.play(FadeIn(lab_1))
        self.play(Create(seg_cos))
        l_cos = M(r"\cos\alpha", color=C_COS, font_size=30).next_to(seg_cos, DOWN, buff=0.12)
        self.play(Write(l_cos))
        self.play(Create(seg_sen), Create(proj_sen), Create(seg_sen_eixo))
        l_sen = M(r"\sen\alpha", color=C_SEN, font_size=30).next_to(seg_sen, RIGHT, buff=0.1)
        self.play(Write(l_sen))

        # dedução no painel direito
        painel_x = 1.9
        d1 = M(r"1^2 = \sen^2\alpha + \cos^2\alpha", font_size=40)
        d1b = Text("(Pitágoras no triângulo do ciclo)", font_size=20, color=GREY_B)
        bloco1 = VGroup(d1, d1b).arrange(DOWN, buff=0.32).move_to([painel_x + 1.4, 2.1, 0])
        res1 = M(r"\sen^2\alpha + \cos^2\alpha = 1", font_size=44, color=AMARELO).move_to(d1)
        self.play(Write(d1), FadeIn(d1b))
        self.wait(0.6)
        self.play(TransformMatchingTex(d1, res1))
        caixa1 = SurroundingRectangle(res1, color=AMARELO, buff=0.12, corner_radius=0.08)
        self.play(Create(caixa1))

        # mostra que vale para qualquer ângulo
        self.play(FadeOut(l_cos), FadeOut(l_sen), FadeOut(lab_1))
        vals = always_redraw(lambda: VGroup(
            M(rf"\cos\alpha = {np.cos(a()):+.2f}".replace(".", "{,}"), color=C_COS, font_size=30),
            M(rf"\sen\alpha = {np.sin(a()):+.2f}".replace(".", "{,}"), color=C_SEN, font_size=30),
            M(rf"\sen^2\alpha+\cos^2\alpha = {np.sin(a())**2 + np.cos(a())**2:.2f}".replace(".", "{,}"), font_size=30),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).move_to([painel_x + 1.4, 0.0, 0]))
        self.play(FadeIn(vals))
        self.play(alfa.animate.set_value(160 * DEGREES), run_time=2.5)
        self.play(alfa.animate.set_value(250 * DEGREES), run_time=2)
        self.play(alfa.animate.set_value(320 * DEGREES), run_time=1.8)
        self.play(alfa.animate.set_value(40 * DEGREES), run_time=2)
        self.wait(0.5)
        self.play(FadeOut(vals), FadeOut(VGroup(bloco1[1], res1, caixa1)))
        guarda1 = M(r"\sen^2\alpha + \cos^2\alpha = 1", font_size=30, color=AMARELO).to_corner(UR, buff=0.4).shift(DOWN * 0.5)
        self.add(guarda1)

        # ---------------- 4. Tangente e secante ----------------
        x_tg = CENTRO[0] + R
        reta_tg = Line([x_tg, CENTRO[1] - R - 0.3, 0], [x_tg, CENTRO[1] + R + 1.2, 0], color=C_TG, stroke_width=2)
        lab_reta_tg = M(r"\tg", color=C_TG, font_size=30).next_to(reta_tg.get_end(), RIGHT, buff=0.1)
        self.play(Create(reta_tg), Write(lab_reta_tg))
        T = lambda: np.array([x_tg, CENTRO[1] + R * np.tan(a()), 0])
        seg_tg = always_redraw(lambda: Line(CENTRO + RIGHT * R, T(), color=C_TG, stroke_width=7))
        seg_sec = always_redraw(lambda: Line(CENTRO, T(), color=C_SEC, stroke_width=5))
        self.play(Create(seg_sec))
        self.play(Create(seg_tg))
        l_tg = M(r"\tg\alpha", color=C_TG, font_size=30).next_to(seg_tg, RIGHT, buff=0.1)
        l_sec = M(r"\sec\alpha", color=C_SEC, font_size=30).next_to(T(), UL, buff=0.12)
        self.play(Write(l_tg), Write(l_sec))

        tri_peq = always_redraw(lambda: Polygon(CENTRO, CENTRO + RIGHT * R * np.cos(a()), ponto(a()),
                                                stroke_width=0, fill_color=C_SEN, fill_opacity=0.25))
        tri_gr = always_redraw(lambda: Polygon(CENTRO, CENTRO + RIGHT * R, T(),
                                               stroke_width=0, fill_color=C_TG, fill_opacity=0.18))
        self.play(FadeIn(tri_gr), FadeIn(tri_peq))
        txt_sem = Text("Os dois triângulos são semelhantes (mesmo α)", font_size=21, color=GREY_B)

        d_tg = VGroup(
            txt_sem,
            M(r"\frac{\tg\alpha}{1} = \frac{\sen\alpha}{\cos\alpha}", font_size=38),
            M(r"\frac{\sec\alpha}{1} = \frac{1}{\cos\alpha}", font_size=38),
            M(r"\sec^2\alpha = 1 + \tg^2\alpha", font_size=38),
        ).arrange(DOWN, buff=0.3).move_to([painel_x + 1.4, 0.3, 0])
        lab_pit2 = Text("(Pitágoras no triângulo maior)", font_size=19, color=GREY_B).next_to(d_tg[3], DOWN, buff=0.1)
        self.play(FadeIn(txt_sem))
        self.play(Write(d_tg[1]))
        self.play(Write(d_tg[2]))
        self.play(Write(d_tg[3]), FadeIn(lab_pit2))
        caixa_tg = SurroundingRectangle(d_tg[3], color=AMARELO, buff=0.1, corner_radius=0.08)
        self.play(Create(caixa_tg))

        # a "pegadinha" do começo
        peg = VGroup(
            M(r"\tg^2\alpha = 1 + \sec^2\alpha", font_size=32, color=C_SEC),
            Text("errado: a secante é a hipotenusa!", font_size=20, color=C_SEC),
        ).arrange(DOWN, buff=0.08).next_to(lab_pit2, DOWN, buff=0.35)
        risco = Line(peg[0].get_left(), peg[0].get_right(), color=C_SEC, stroke_width=4)
        self.play(FadeIn(peg[0]))
        self.play(Create(risco), FadeIn(peg[1]))
        self.wait(1.5)
        self.play(FadeOut(VGroup(l_tg, l_sec)))
        self.play(alfa.animate.set_value(55 * DEGREES), run_time=1.6)
        self.play(alfa.animate.set_value(20 * DEGREES), run_time=1.6)
        self.play(alfa.animate.set_value(40 * DEGREES), run_time=1.2)
        self.play(FadeOut(VGroup(d_tg, lab_pit2, caixa_tg, peg, risco, tri_gr, tri_peq)))
        guarda2 = M(r"\sec^2\alpha = 1 + \tg^2\alpha", font_size=30, color=AMARELO).next_to(guarda1, DOWN, buff=0.15, aligned_edge=RIGHT)
        self.add(guarda2)

        # ---------------- 5. Cotangente e cossecante ----------------
        y_cot = CENTRO[1] + R
        reta_cot = Line([CENTRO[0] - R - 0.4, y_cot, 0], [CENTRO[0] + R + 1.6, y_cot, 0], color=C_COTG, stroke_width=2)
        lab_reta_cot = M(r"\cotg", color=C_COTG, font_size=30).next_to(reta_cot.get_end(), UP, buff=0.1)
        self.play(Create(reta_cot), Write(lab_reta_cot))
        Cp = lambda: np.array([CENTRO[0] + R / np.tan(a()), y_cot, 0])
        seg_cot = always_redraw(lambda: Line(CENTRO + UP * R, Cp(), color=C_COTG, stroke_width=7))
        seg_cossec = always_redraw(lambda: Line(CENTRO, Cp(), color=C_COSSEC, stroke_width=5))
        self.play(Create(seg_cossec))
        self.play(Create(seg_cot))
        l_cot = M(r"\cotg\alpha", color=C_COTG, font_size=30).next_to(seg_cot, UP, buff=0.12)
        l_csc = M(r"\cossec\alpha", color=C_COSSEC, font_size=28).next_to(CENTRO + 0.86 * (Cp() - CENTRO), RIGHT, buff=0.12)
        self.play(Write(l_cot), Write(l_csc))

        tri_cot = always_redraw(lambda: Polygon(CENTRO, CENTRO + UP * R, Cp(), stroke_width=0,
                                                fill_color=C_COTG, fill_opacity=0.18))
        self.play(FadeIn(tri_cot))
        d_cot = VGroup(
            Text("Semelhança de novo (α aparece no topo)", font_size=20, color=GREY_B),
            M(r"\cotg\alpha = \frac{\cos\alpha}{\sen\alpha} = \frac{1}{\tg\alpha}", font_size=38),
            M(r"\cossec\alpha = \frac{1}{\sen\alpha}", font_size=38),
            M(r"\cossec^2\alpha = 1 + \cotg^2\alpha", font_size=38),
        ).arrange(DOWN, buff=0.3).move_to([painel_x + 1.6, -0.1, 0])
        for d in d_cot:
            self.play(Write(d) if isinstance(d, MathTex) else FadeIn(d), run_time=1.1)
        caixa_cot = SurroundingRectangle(d_cot[3], color=AMARELO, buff=0.1, corner_radius=0.08)
        self.play(Create(caixa_cot))
        self.wait(1.5)
        self.play(FadeOut(VGroup(d_cot, caixa_cot, tri_cot, l_cot, l_csc, guarda1, guarda2)))

        # ---------------- 6. Tudo junto ----------------
        resumo = VGroup(
            M(r"\sen^2\alpha + \cos^2\alpha = 1", font_size=34),
            M(r"\tg\alpha = \frac{\sen\alpha}{\cos\alpha} \qquad \cotg\alpha = \frac{\cos\alpha}{\sen\alpha}", font_size=34),
            M(r"\sec\alpha = \frac{1}{\cos\alpha} \qquad \cossec\alpha = \frac{1}{\sen\alpha}", font_size=34),
            M(r"\sec^2\alpha = 1 + \tg^2\alpha", font_size=34),
            M(r"\cossec^2\alpha = 1 + \cotg^2\alpha", font_size=34),
        ).arrange(DOWN, buff=0.32, aligned_edge=LEFT).move_to([painel_x + 1.5, 0.1, 0])
        tit_res = Text("As seis funções no ciclo", font_size=26, color=AMARELO).next_to(resumo, UP, buff=0.35)
        self.play(FadeIn(tit_res), LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for r in resumo], lag_ratio=0.2))
        self.play(alfa.animate.set_value(52 * DEGREES), run_time=2.5)
        self.play(alfa.animate.set_value(35 * DEGREES), run_time=2.5)
        self.play(alfa.animate.set_value(45 * DEGREES), run_time=1.5)
        nota = M(r"\alpha = 45^\circ:\ \sen = \cos,\ \ \tg = \cotg = 1", font_size=30, color=GREY_A).to_edge(DOWN, buff=0.3).shift(RIGHT * 2.8)
        self.play(FadeIn(nota))
        self.wait(3)
