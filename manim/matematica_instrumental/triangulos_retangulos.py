"""
Triângulos Retângulos notáveis — isósceles (45°), 30°–60° e pitagórico 3/4/5
Baseada na aula "Triângulos Retângulos" (Matemática Instrumental).

Renderizar:
    manim -qh manim/matematica_instrumental/triangulos_retangulos.py TriangulosRetangulos
"""
from manim import *
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from comum import Ritmo
import numpy as np

FUNDO = "#0f1724"
AZUL = "#58c4dd"
VERDE = "#83c167"
LARANJA = "#f4a261"
VERMELHO = "#fc6255"
AMARELO = "#ffd166"
ROXO = "#b48ead"

TEX = TexTemplate()
TEX.add_to_preamble(r"\DeclareMathOperator{\sen}{sen}")


def M(*s, **kw):
    return MathTex(*s, tex_template=TEX, **kw)


def angulo_reto(v, a, b, tam=0.25, cor=WHITE):
    return RightAngle(Line(v, a), Line(v, b), length=tam, color=cor, stroke_width=2)


def rotulo_lado(p, q, texto, lado=1, buff=0.3, cor=WHITE, fs=34):
    """Rótulo no meio do segmento pq, deslocado para um dos lados."""
    meio = (np.array(p) + np.array(q)) / 2
    d = np.array(q) - np.array(p)
    n = np.array([-d[1], d[0], 0]) / (np.linalg.norm(d) + 1e-9)
    return M(texto, color=cor, font_size=fs).move_to(meio + lado * buff * n)


def grade(n, s, cor, opac=0.35):
    g = VGroup()
    for i in range(n):
        for j in range(n):
            g.add(Square(side_length=s, stroke_width=1.2, stroke_color=cor,
                         fill_color=cor, fill_opacity=opac).move_to([(i + 0.5) * s, (j + 0.5) * s, 0]))
    return g


class TriangulosRetangulos(Ritmo, Scene):
    def construct(self):
        self.camera.background_color = FUNDO

        titulo = Text("Triângulos Retângulos Notáveis", font_size=46, weight=BOLD)
        sub = VGroup(
            Text("Isósceles (45°)", font_size=28, color=AZUL),
            Text("30° – 60°", font_size=28, color=VERDE),
            Text("Pitagórico 3 / 4 / 5", font_size=28, color=LARANJA),
        ).arrange(RIGHT, buff=0.8).next_to(titulo, DOWN, buff=0.5)
        self.play(Write(titulo))
        self.play(LaggedStart(*[FadeIn(s, shift=UP * 0.2) for s in sub], lag_ratio=0.3))
        self.wait(1)
        self.play(FadeOut(sub), FadeOut(titulo))

        # =============== 1. ISÓSCELES ===============
        sec = Text("Triângulo retângulo isósceles", font_size=32, color=AZUL).to_edge(UP, buff=0.35)
        self.play(FadeIn(sec))
        L = 3.4
        o = np.array([-5.4, -2.3, 0])
        A, B, C, D = o, o + RIGHT * L, o + RIGHT * L + UP * L, o + UP * L
        quad = Polygon(A, B, C, D, color=WHITE, stroke_width=3)
        la = VGroup(rotulo_lado(A, B, "a", -1), rotulo_lado(B, C, "a", -1),
                    rotulo_lado(C, D, "a", -1), rotulo_lado(D, A, "a", -1))
        txt_q = Text("Comece por um quadrado de lado a", font_size=24, color=GREY_B).move_to([2.6, 2.2, 0])
        self.play(Create(quad), FadeIn(la), FadeIn(txt_q))
        diag = Line(A, C, color=AZUL, stroke_width=5)
        lx = rotulo_lado(A, C, "x", 1, cor=AZUL)
        self.play(Create(diag), Write(lx))
        a1 = Angle(Line(A, B), Line(A, C), radius=0.6, color=AMARELO)
        a2 = Angle(Line(C, A), Line(C, B), radius=0.6, color=AMARELO)
        t45a = M(r"45^\circ", font_size=26, color=AMARELO).move_to(A + 0.95 * np.array([np.cos(PI / 8), np.sin(PI / 8), 0]))
        t45b = M(r"45^\circ", font_size=26, color=AMARELO).move_to(C + 0.95 * np.array([-np.sin(PI / 8), -np.cos(PI / 8), 0]))
        ret = angulo_reto(B, A, C)
        tri = Polygon(A, B, C, fill_color=AZUL, fill_opacity=0.25, stroke_width=0)
        self.play(FadeIn(tri), Create(a1), Create(a2), Write(t45a), Write(t45b), Create(ret))
        txt_d = Text("A diagonal forma dois triângulos 45°–45°–90°",
                     font_size=22, color=GREY_B).next_to(txt_q, DOWN, buff=0.2)
        self.play(FadeIn(txt_d))

        pit = VGroup(
            Text("Pitágoras:", font_size=26, color=GREY_A),
            M(r"x^2 = a^2 + a^2"),
            M(r"x^2 = 2a^2"),
            M(r"x = a\sqrt{2}", color=AZUL, font_size=52),
        ).arrange(DOWN, buff=0.3).move_to([2.6, -0.5, 0])
        for p in pit:
            self.play(Write(p) if isinstance(p, MathTex) else FadeIn(p), run_time=0.9)
        cx = SurroundingRectangle(pit[3], color=AMARELO, buff=0.15, corner_radius=0.1)
        self.play(Create(cx))
        ex = M(r"a = 8 \Rightarrow x = 8\sqrt{2}", font_size=34, color=GREY_A).next_to(cx, DOWN, buff=0.35)
        self.play(FadeIn(ex))
        self.wait(1.5)
        self.play(FadeOut(Group(*self.mobjects)))

        # =============== 2. 30° – 60° ===============
        sec = Text("Triângulo retângulo 30° – 60°", font_size=32, color=VERDE).to_edge(UP, buff=0.35)
        self.play(FadeIn(sec))
        s = 4.0
        P1 = np.array([-5.6, -2.4, 0])
        P2 = P1 + RIGHT * s
        P3 = P1 + np.array([s / 2, s * np.sqrt(3) / 2, 0])
        eq = Polygon(P1, P2, P3, color=WHITE, stroke_width=3)
        l2a = VGroup(rotulo_lado(P1, P2, "2a", -1), rotulo_lado(P2, P3, "2a", -1), rotulo_lado(P3, P1, "2a", -1))
        txt_e = Text("Comece por um triângulo equilátero de lado 2a", font_size=24, color=GREY_B).move_to([2.6, 2.4, 0])
        self.play(Create(eq), FadeIn(l2a), FadeIn(txt_e))
        H = (P1 + P2) / 2
        alt = DashedLine(P3, H, color=VERDE, stroke_width=4)
        txt_h = Text("A altura divide o equilátero ao meio", font_size=22, color=GREY_B).next_to(txt_e, DOWN, buff=0.2)
        self.play(Create(alt), FadeIn(txt_h))
        metade = Polygon(H, P2, P3, fill_color=VERDE, fill_opacity=0.25, stroke_color=VERDE, stroke_width=3)
        esquerda = Polygon(P1, H, P3, fill_color=GREY_D, fill_opacity=0.4, stroke_width=0)
        self.play(FadeIn(metade), FadeIn(esquerda))
        self.play(FadeOut(esquerda), FadeOut(l2a[0]), FadeOut(l2a[2]), FadeOut(eq))
        la_ = rotulo_lado(H, P2, "a", -1, cor=VERDE)
        lh = M("h", color=VERDE).next_to(Line(H, P3), LEFT, buff=0.15)
        r2 = angulo_reto(H, P2, P3)
        ang60 = Angle(Line(P2, P3), Line(P2, H), radius=0.55, color=AMARELO, other_angle=False)
        ang30 = Angle(Line(P3, H), Line(P3, P2), radius=0.75, color=AMARELO)
        t60 = M(r"60^\circ", font_size=26, color=AMARELO).move_to(P2 + np.array([-0.85, 0.35, 0]))
        t30 = M(r"30^\circ", font_size=26, color=AMARELO).move_to(P3 + np.array([0.28, -1.05, 0]))
        self.play(Write(la_), Write(lh), Create(r2))
        self.play(Create(ang60), Create(ang30), Write(t60), Write(t30))

        pit2 = VGroup(
            M(r"(2a)^2 = a^2 + h^2"),
            M(r"4a^2 - a^2 = h^2 \Rightarrow h^2 = 3a^2"),
            M(r"h = a\sqrt{3}", color=VERDE, font_size=50),
        ).arrange(DOWN, buff=0.3).move_to([2.6, 0.4, 0])
        for p in pit2:
            self.play(Write(p), run_time=1.0)
        lh2 = M(r"a\sqrt{3}", color=VERDE).next_to(Line(H, P3), LEFT, buff=0.15)
        self.play(Transform(lh, lh2))

        olho = Text("Olho no oposto!", font_size=26, color=AMARELO).move_to([2.6, -1.35, 0])
        seta30 = Arrow(P3 + DOWN * 1.45 + RIGHT * 0.3, (H + P2) / 2 + UP * 0.15, buff=0.05, color=AMARELO, stroke_width=3)
        self.play(FadeIn(olho), GrowArrow(seta30))
        reg = VGroup(
            M(r"\text{oposto ao } 30^\circ:\ a \ (\text{metade da hipotenusa})", font_size=28),
            M(r"\text{oposto ao } 60^\circ:\ a\sqrt{3}", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(olho, DOWN, buff=0.25)
        self.play(FadeIn(reg[0]))
        seta60 = Arrow(P2 + LEFT * 1.4 + UP * 0.3, (H + P3) / 2 + RIGHT * 0.12, buff=0.05, color=AMARELO, stroke_width=3)
        self.play(ReplacementTransform(seta30, seta60), FadeIn(reg[1]))
        self.wait(1)
        self.play(FadeOut(VGroup(pit2, olho, reg, seta60, txt_e, txt_h)))
        trig = VGroup(
            M(r"\sen 30^\circ = \frac{a}{2a} = \frac{1}{2}"),
            M(r"\cos 30^\circ = \frac{a\sqrt{3}}{2a} = \frac{\sqrt{3}}{2}"),
            M(r"\sen 60^\circ = \frac{\sqrt{3}}{2} \qquad \cos 60^\circ = \frac{1}{2}", font_size=40),
        ).arrange(DOWN, buff=0.4).move_to([2.6, 0.3, 0])
        for t in trig:
            self.play(Write(t), run_time=1.1)
        self.wait(1.5)
        self.play(FadeOut(Group(*self.mobjects)))

        # =============== 3. PITAGÓRICO 3/4/5 ===============
        sec = Text("Triângulo pitagórico 3 / 4 / 5", font_size=32, color=LARANJA).to_edge(UP, buff=0.35)
        self.play(FadeIn(sec))
        u = 0.5
        O = np.array([-2.8, -0.75, 0])
        Av = O + LEFT * 4 * u
        Bv = O + UP * 3 * u
        tri3 = Polygon(Av, O, Bv, color=WHITE, stroke_width=3, fill_color=LARANJA, fill_opacity=0.2)
        reto3 = angulo_reto(O, Av, Bv, 0.2)
        self.play(Create(tri3), Create(reto3))
        l4 = rotulo_lado(Av, O, "4", -1, buff=0.25, fs=30)
        l3 = rotulo_lado(O, Bv, "3", -1, buff=0.25, fs=30)
        l5 = rotulo_lado(Bv, Av, "5", -1, buff=0.3, fs=30)

        g16 = grade(4, u, AZUL).shift(Av + DOWN * 4 * u)
        g9 = grade(3, u, VERDE).shift(O)
        phi = np.arctan2(3, 4)
        g25 = grade(5, u, LARANJA).rotate(phi, about_point=ORIGIN).shift(Av)
        self.play(LaggedStart(*[FadeIn(q) for q in g9], lag_ratio=0.05), run_time=1.2)
        self.play(LaggedStart(*[FadeIn(q) for q in g16], lag_ratio=0.04), run_time=1.4)
        self.play(LaggedStart(*[FadeIn(q) for q in g25], lag_ratio=0.03), run_time=1.6)
        self.add(tri3)
        n9 = M("9", color=VERDE, font_size=40).move_to(g9)
        n16 = M("16", color=AZUL, font_size=40).move_to(g16)
        n25 = M("25", color=LARANJA, font_size=40).move_to(g25)
        for n_ in (n9, n16, n25):
            n_.add_background_rectangle(color=FUNDO, opacity=0.8, buff=0.06)
        self.play(Write(n9), Write(n16), Write(n25))
        conta = M(r"3^2 + 4^2 = 5^2", r"\quad\Rightarrow\quad", r"9 + 16 = 25", font_size=40).move_to([3.4, 2.2, 0])
        self.play(Write(conta[0]))
        self.play(Write(conta[1]), Write(conta[2]))
        self.wait(1)

        # ângulo alfa em A (oposto ao lado 3)
        aA = Angle(Line(Av, O), Line(Av, Bv), radius=0.6, color=AMARELO)
        tA = M(r"\alpha", color=AMARELO, font_size=32).move_to(Av + np.array([0.8, 0.25, 0]))
        self.play(FadeOut(VGroup(g9, g16, g25, n9, n16, n25)), Write(l3), Write(l4), Write(l5), Create(aA), Write(tA))
        self.play(VGroup(tri3, reto3, l3, l4, l5, aA, tA).animate.scale(1.6, about_point=O).shift(RIGHT * 0.6 + DOWN * 0.4))
        olho = Text("Olho no oposto!", font_size=24, color=AMARELO).move_to([3.4, 1.2, 0])
        sa = VGroup(
            M(r"\sen\alpha = \frac{\text{oposto}}{\text{hipotenusa}} = \frac{3}{5} = 0{,}6"),
            M(r"\cos\alpha = \frac{\text{adjacente}}{\text{hipotenusa}} = \frac{4}{5} = 0{,}8"),
        ).arrange(DOWN, buff=0.35).next_to(olho, DOWN, buff=0.3).scale(0.85)
        self.play(FadeIn(olho))
        self.play(Write(sa[0]))
        self.play(Write(sa[1]))
        self.wait(1)

        mult = VGroup(
            Text("Múltiplos também são 3/4/5:", font_size=24, color=GREY_A),
            M(r"3x,\ 4x,\ 5x \;\rightarrow\; 6,8,10 \;\;|\;\; 9,12,15 \;\;|\;\; 15,20,25", font_size=32),
        ).arrange(DOWN, buff=0.15).to_edge(DOWN, buff=0.4).shift(RIGHT * 1.8)
        self.play(FadeIn(mult[0]), Write(mult[1]))
        # anima múltiplos nos rótulos
        for k in (2, 3, 5):
            novo = VGroup(
                M(str(3 * k), font_size=30).move_to(l3), M(str(4 * k), font_size=30).move_to(l4),
                M(str(5 * k), font_size=30).move_to(l5))
            self.play(Transform(l3, novo[0]), Transform(l4, novo[1]), Transform(l5, novo[2]), run_time=0.7)
            self.wait(0.4)
        self.wait(1)
        self.play(FadeOut(Group(*self.mobjects)))

        # =============== 4. APLICAÇÃO: PLANO INCLINADO ===============
        sec = Text("Aplicação: plano inclinado", font_size=32, color=ROXO).to_edge(UP, buff=0.35)
        self.play(FadeIn(sec))
        th = np.arctan2(3, 4)
        base0 = np.array([-6.2, -2.6, 0])
        comp = 6.4
        topo = base0 + comp * np.array([1, 0, 0]) + comp * np.tan(th) * UP
        rampa = Polygon(base0, base0 + RIGHT * comp, topo, fill_color="#2a3a55", fill_opacity=1, stroke_color=GREY_B)
        aR = Angle(Line(base0, base0 + RIGHT), Line(base0, topo), radius=0.9, color=AMARELO)
        tR = M(r"\theta", color=AMARELO, font_size=32).move_to(base0 + np.array([1.2, 0.3, 0]))
        self.play(FadeIn(rampa), Create(aR), Write(tR))
        dir_r = np.array([np.cos(th), np.sin(th), 0])
        nor = np.array([-np.sin(th), np.cos(th), 0])
        cpos = base0 + 4.3 * dir_r
        bloco = Square(side_length=1.0, fill_color=LARANJA, fill_opacity=1, stroke_color=WHITE).rotate(th)
        bloco.move_to(cpos + nor * 0.5)
        cm = bloco.get_center()
        self.play(FadeIn(bloco, shift=DOWN * 0.3))
        k = 0.024  # 1 N -> unidades
        Pv = Arrow(cm, cm + DOWN * 100 * k, buff=0, color=VERMELHO, stroke_width=6)
        tP = M(r"P = 100\,\text{N}", color=VERMELHO, font_size=30).next_to(Pv.get_end(), DOWN, buff=0.12)
        self.play(GrowArrow(Pv), Write(tP))
        Px = Arrow(cm, cm - dir_r * 60 * k, buff=0, color=AZUL, stroke_width=6)
        Py = Arrow(cm, cm - nor * 80 * k, buff=0, color=VERDE, stroke_width=6)
        tr1 = DashedLine(Px.get_end(), Pv.get_end(), color=GREY_B)
        tr2 = DashedLine(Py.get_end(), Pv.get_end(), color=GREY_B)
        tPx = M(r"P_x", color=AZUL, font_size=30).next_to(Px.get_end(), UL, buff=0.08)
        tPy = M(r"P_y", color=VERDE, font_size=30).next_to(Py.get_end(), UR, buff=0.08)
        self.play(GrowArrow(Px), GrowArrow(Py), Create(tr1), Create(tr2), Write(tPx), Write(tPy))
        tri_f = Polygon(cm, Py.get_end(), Pv.get_end(), fill_color=LARANJA, fill_opacity=0.25, stroke_width=0)
        tth = M(r"\theta", color=AMARELO, font_size=28).move_to(cm + DOWN * 1.05 + RIGHT * 0.22)
        self.play(FadeIn(tri_f), Write(tth))

        cont = VGroup(
            M(r"\sen\theta = 0{,}6 \Rightarrow \text{triângulo } 3/4/5", font_size=34),
            M(r"P = 5 \times 20 = 100\,\text{N}", font_size=34),
            M(r"P_x = 3 \times 20 = 60\,\text{N}", color=AZUL, font_size=38),
            M(r"P_y = 4 \times 20 = 80\,\text{N}", color=VERDE, font_size=38),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.3).move_to([3.6, 1.0, 0])
        for c in cont:
            self.play(Write(c), run_time=1.0)
        obs = M(r"P_x = P\,\sen\theta \qquad P_y = P\cos\theta", font_size=34, color=AMARELO).next_to(cont, DOWN, buff=0.45)
        self.play(Write(obs))
        self.wait(2)
        self.play(FadeOut(Group(*self.mobjects)))

        # =============== 5. RESUMO ===============
        tit = Text("Resumo", font_size=36, weight=BOLD).to_edge(UP, buff=0.4)
        self.play(FadeIn(tit))

        def mini(pts, cor, rotulos):
            t = Polygon(*pts, color=cor, fill_color=cor, fill_opacity=0.2, stroke_width=3)
            return VGroup(t, *rotulos)

        q = 2.3
        b1 = np.array([-6.3, -1.3, 0])
        t1 = mini([b1, b1 + RIGHT * q * 1.2, b1 + UP * q * 1.2], AZUL, [
            rotulo_lado(b1, b1 + RIGHT * q * 1.2, "a", -1, fs=36), rotulo_lado(b1 + UP * q * 1.2, b1, "a", -1, fs=36),
            rotulo_lado(b1 + RIGHT * q * 1.2, b1 + UP * q * 1.2, r"a\sqrt{2}", -1, buff=0.5, fs=36, cor=AZUL)])
        b2 = np.array([-2.1, -1.3, 0])
        t2 = mini([b2, b2 + RIGHT * q * np.sqrt(3) * 0.9, b2 + UP * q * 0.9], VERDE, [
            rotulo_lado(b2, b2 + RIGHT * q * np.sqrt(3) * 0.9, r"a\sqrt{3}", -1, fs=36), rotulo_lado(b2 + UP * q * 0.9, b2, "a", -1, fs=36),
            rotulo_lado(b2 + RIGHT * q * np.sqrt(3) * 0.9, b2 + UP * q * 0.9, "2a", -1, buff=0.4, fs=36, cor=VERDE),
            M(r"30^\circ", font_size=28, color=AMARELO).move_to(b2 + RIGHT * (q * np.sqrt(3) * 0.9 - 0.85) + UP * 0.2)])
        b3 = np.array([2.9, -1.3, 0])
        t3 = mini([b3, b3 + RIGHT * 4 * 0.75, b3 + UP * 3 * 0.75], LARANJA, [
            rotulo_lado(b3, b3 + RIGHT * 3.0, "4x", -1, fs=36), rotulo_lado(b3 + UP * 2.25, b3, "3x", -1, fs=36),
            rotulo_lado(b3 + RIGHT * 3.0, b3 + UP * 2.25, "5x", -1, buff=0.5, fs=36, cor=LARANJA)])
        legendas = VGroup(
            Text("Isósceles 45°", font_size=28, color=AZUL).next_to(t1, DOWN, buff=0.5),
            Text("30° – 60°", font_size=28, color=VERDE).next_to(t2, DOWN, buff=0.5),
            Text("3 / 4 / 5", font_size=28, color=LARANJA).next_to(t3, DOWN, buff=0.5),
        )
        self.play(LaggedStart(FadeIn(t1), FadeIn(t2), FadeIn(t3), lag_ratio=0.4), run_time=2)
        self.play(FadeIn(legendas))
        fim = Text("Olho no oposto!", font_size=30, color=AMARELO).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(fim, scale=1.2))
        self.wait(2.5)
