"""
Lançamento Oblíquo — animação em Manim
Baseada na aula "VETORIAL_05 - Lançamento Oblíquo" (pasta Física comigo).

Como renderizar (na raiz do repositório):
    manim -qh manim/cinematica_vetorial/lancamento_obliquo.py LancamentoObliquo
    (-ql = rápido/baixa qualidade para testar, -qh = 1080p para usar em aula)

Valores do exemplo: v0 = 20 m/s, θ = 53° (cos = 0,6; sen = 0,8), g = 10 m/s²
    v0x = 12 m/s, v0y = 16 m/s, ts = 1,6 s, hmáx = 12,8 m, D = 38,4 m
"""
from manim import *
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from comum import Ritmo
import numpy as np

# "sen" em vez de "sin" (notação brasileira) já está escrito nas fórmulas com \operatorname{sen}

# ---------- parâmetros físicos ----------
V0 = 20.0
COS, SEN = 0.6, 0.8          # θ ≈ 53°
G = 10.0
V0X, V0Y = V0 * COS, V0 * SEN
TS = V0Y / G                 # tempo de subida
HMAX = V0Y**2 / (2 * G)
D = 2 * V0X * TS

# ---------- escala da tela ----------
ORIGEM = np.array([-6.0, -2.4, 0])
ESC = 0.19                   # 1 m -> 0,19 unidade de tela (trajetória fica à esquerda; textos à direita)
K_VET = 0.085                # 1 m/s -> 0,085 unidade (tamanho dos vetores)

COR_VX = BLUE_C
COR_VY = GREEN_C
COR_V = RED_C
COR_BOLA = RED_E


def pos(t):
    x = V0X * t
    y = V0Y * t - G * t**2 / 2
    return ORIGEM + ESC * np.array([x, y, 0])


def vy(t):
    return V0Y - G * t


def seta(inicio, vetor, cor):
    """Seta que não some quando o vetor fica muito pequeno."""
    if np.linalg.norm(vetor) < 0.05:
        return VGroup(Dot(inicio, radius=0.02, color=cor))
    return Arrow(inicio, inicio + vetor, buff=0, color=cor,
                 stroke_width=5, max_tip_length_to_length_ratio=0.25)


class LancamentoObliquo(Ritmo, Scene):
    def construct(self):
        self.camera.background_color = "#0f1724"

        # ---------- 1. Título ----------
        titulo = Text("Lançamento Oblíquo", font_size=48, weight=BOLD)
        sub = Text("Cinemática Vetorial", font_size=26, color=GREY_B).next_to(titulo, DOWN)
        self.play(Write(titulo), FadeIn(sub, shift=UP * 0.3))
        self.wait(0.8)
        self.play(titulo.animate.scale(0.6).to_corner(UL), FadeOut(sub))

        # ---------- 2. Cenário ----------
        chao = Line(ORIGEM + LEFT * 0.4, ORIGEM + RIGHT * (ESC * D + 0.6), color=GREY_B)
        hachura = VGroup(*[
            Line(ORIGEM + RIGHT * (x), ORIGEM + RIGHT * (x - 0.25) + DOWN * 0.25,
                 color=GREY_D, stroke_width=2)
            for x in np.arange(-0.2, ESC * D + 0.6, 0.3)
        ])
        eixo_y = Arrow(ORIGEM + DOWN * 0.1, ORIGEM + UP * (ESC * HMAX + 1.3),
                       buff=0, color=GREY_B, stroke_width=3)
        lab_y = MathTex("y", color=GREY_B).next_to(eixo_y, UP, buff=0.1)
        lab_x = MathTex("x", color=GREY_B).next_to(chao, RIGHT, buff=0.1)
        g_seta = Arrow(UP * 3.1 + LEFT * 3.6, UP * 1.9 + LEFT * 3.6, buff=0,
                       color=YELLOW, stroke_width=5)
        g_lab = MathTex(r"\vec g", color=YELLOW).next_to(g_seta, RIGHT, buff=0.1)

        self.play(Create(chao), Create(hachura), GrowArrow(eixo_y),
                  FadeIn(lab_x), FadeIn(lab_y))
        self.play(GrowArrow(g_seta), Write(g_lab))

        # ---------- 3. Velocidade inicial e decomposição ----------
        bola = Dot(ORIGEM, radius=0.13, color=COR_BOLA)
        v0_vet = K_VET * np.array([V0X, V0Y, 0])
        v0 = Arrow(ORIGEM, ORIGEM + v0_vet, buff=0, color=COR_V, stroke_width=6)
        v0_lab = MathTex(r"\vec v_0", color=COR_V).next_to(v0.get_end(), UL, buff=0.05)
        arco = Arc(radius=0.55, start_angle=0, angle=np.arctan2(V0Y, V0X),
                   arc_center=ORIGEM, color=WHITE)
        theta = MathTex(r"\theta").move_to(ORIGEM + 0.8 * np.array([np.cos(0.47), np.sin(0.47), 0]))

        self.play(FadeIn(bola, scale=0.5))
        self.play(GrowArrow(v0), Write(v0_lab))
        self.play(Create(arco), Write(theta))

        v0x = Arrow(ORIGEM, ORIGEM + K_VET * V0X * RIGHT, buff=0, color=COR_VX, stroke_width=6)
        v0y = Arrow(ORIGEM, ORIGEM + K_VET * V0Y * UP, buff=0, color=COR_VY, stroke_width=6)
        tracejado = VGroup(
            DashedLine(v0x.get_end(), ORIGEM + v0_vet, color=GREY_B),
            DashedLine(v0y.get_end(), ORIGEM + v0_vet, color=GREY_B),
        )
        v0x_lab = MathTex(r"v_{0x}", color=COR_VX, font_size=34).next_to(v0x, DOWN, buff=0.12)
        v0y_lab = MathTex(r"v_{0y}", color=COR_VY, font_size=34).next_to(v0y, LEFT, buff=0.12)

        decomp = VGroup(
            MathTex(r"v_{0x} = v_0 \cdot \cos\theta", color=COR_VX),
            MathTex(r"v_{0y} = v_0 \cdot \operatorname{sen}\theta", color=COR_VY),
        ).arrange(DOWN, aligned_edge=LEFT).scale(0.8).to_corner(UR).shift(DOWN * 0.25)
        caixa_decomp = SurroundingRectangle(decomp, color=GREY_C, buff=0.15, corner_radius=0.1)

        self.play(Create(tracejado))
        self.play(GrowArrow(v0x), Write(v0x_lab), Write(decomp[0]))
        self.play(GrowArrow(v0y), Write(v0y_lab), Write(decomp[1]))
        self.play(Create(caixa_decomp))
        self.wait(1)

        # Ideia central: dois movimentos independentes
        ideia = VGroup(
            Text("Horizontal: M.U.  (vₓ constante)", font_size=24, color=COR_VX),
            Text("Vertical: M.U.V.  (aceleração = g)", font_size=24, color=COR_VY),
        ).arrange(DOWN, aligned_edge=RIGHT).next_to(caixa_decomp, DOWN, buff=0.3, aligned_edge=RIGHT)
        self.play(FadeIn(ideia[0], shift=LEFT * 0.3))
        self.play(FadeIn(ideia[1], shift=LEFT * 0.3))
        self.wait(1.5)

        self.play(FadeOut(VGroup(v0, v0_lab, v0x, v0y, v0x_lab, v0y_lab, tracejado)))

        # ---------- 4. Movimento com vetores ----------
        t = ValueTracker(0)
        bola.add_updater(lambda m: m.move_to(pos(t.get_value())))

        vx_seta = always_redraw(lambda: seta(pos(t.get_value()), K_VET * V0X * RIGHT, COR_VX))
        vy_seta = always_redraw(lambda: seta(pos(t.get_value()), K_VET * vy(t.get_value()) * UP, COR_VY))
        v_seta = always_redraw(lambda: seta(
            pos(t.get_value()), K_VET * np.array([V0X, vy(t.get_value()), 0]), COR_V))

        relogio = always_redraw(lambda: MathTex(
            rf"t = {t.get_value():.2f}\,\text{{s}}".replace(".", "{,}"),
            font_size=36).move_to([3.3, -0.35, 0], aligned_edge=LEFT))
        painel_vy = always_redraw(lambda: MathTex(
            rf"v_y = {vy(t.get_value()):+.1f}\,\text{{m/s}}".replace(".", "{,}"),
            color=COR_VY, font_size=34).move_to([3.3, -1.0, 0], aligned_edge=LEFT))
        painel_vx = always_redraw(lambda: MathTex(
            rf"v_x = {V0X:.1f}\,\text{{m/s}}".replace(".", "{,}"),
            color=COR_VX, font_size=34).move_to([3.3, -1.65, 0], aligned_edge=LEFT))

        trajetoria = ParametricFunction(pos, t_range=[0, 2 * TS], color=GREY_B)
        trajetoria = DashedVMobject(trajetoria, num_dashes=60)

        self.play(FadeIn(vx_seta), FadeIn(vy_seta), FadeIn(v_seta),
                  FadeIn(relogio), FadeIn(painel_vy), FadeIn(painel_vx))
        self.add(bola)

        # Subida
        rastro = TracedPath(bola.get_center, stroke_color=GREY_B, stroke_width=2,
                            dissipating_time=None)
        self.add(rastro)
        self.play(t.animate.set_value(TS), run_time=4, rate_func=linear)
        self.wait(0.3)

        # No ponto mais alto
        topo = pos(TS)
        destaque = Circle(radius=0.3, color=YELLOW).move_to(topo)
        txt_topo = MathTex(r"v_y = 0", color=COR_VY, font_size=34).next_to(topo, UP, buff=0.35)
        txt_vmin = MathTex(r"v_{\min} = v_{0x}", color=COR_VX, font_size=34).next_to(txt_topo, RIGHT, buff=0.5)
        txt_ts = MathTex(r"t = t_s", font_size=34).next_to(txt_topo, LEFT, buff=0.5)
        self.play(Create(destaque), Write(txt_topo))
        self.play(Write(txt_vmin), Write(txt_ts))

        linha_h = DashedLine(topo, np.array([topo[0], ORIGEM[1], 0]), color=WHITE)
        lab_h = MathTex(r"h_{\text{máx}}", font_size=34).next_to(linha_h, RIGHT, buff=0.1)
        self.play(Create(linha_h), Write(lab_h))
        self.wait(1)
        self.play(FadeOut(destaque))

        # Descida
        self.play(t.animate.set_value(2 * TS), run_time=4, rate_func=linear)
        bola.clear_updaters()
        fim = pos(2 * TS)
        txt_fim = MathTex(r"t = 2\,t_s", font_size=34).next_to(fim, UL, buff=0.35)
        alcance = BraceBetweenPoints(ORIGEM, fim, direction=DOWN, color=WHITE).shift(DOWN * 0.3)
        lab_d = MathTex(r"D = \Delta S_x", font_size=36).next_to(alcance, DOWN, buff=0.1)
        self.play(Write(txt_fim))
        self.play(GrowFromCenter(alcance), Write(lab_d))
        self.wait(1.5)

        # ---------- 5. Fórmulas ----------
        cena = VGroup(chao, hachura, eixo_y, lab_x, lab_y, bola, arco, theta, rastro,
                      txt_topo, txt_vmin, txt_ts, linha_h, lab_h, txt_fim, alcance, lab_d,
                      vx_seta, vy_seta, v_seta)
        for m in (vx_seta, vy_seta, v_seta):
            m.clear_updaters()
        self.play(FadeOut(VGroup(relogio, painel_vx, painel_vy, ideia, decomp, caixa_decomp,
                                 g_seta, g_lab)))
        self.remove(relogio, painel_vx, painel_vy)
        self.play(cena.animate.scale(0.55).to_corner(DL, buff=0.3))

        f_ts = VGroup(
            Text("Tempo de subida (no topo, vᵧ = 0):", font_size=24, color=COR_VY),
            MathTex(r"0 = v_{0y} - g\,t_s \;\Rightarrow\; t_s = \frac{v_0\,\operatorname{sen}\theta}{g}"),
        ).arrange(DOWN, aligned_edge=LEFT)
        f_h = VGroup(
            Text("Altura máxima (Torricelli na vertical):", font_size=24, color=COR_VY),
            MathTex(r"0 = v_{0y}^2 - 2\,g\,h_{\text{máx}} \;\Rightarrow\; h_{\text{máx}} = \frac{v_0^2\,\operatorname{sen}^2\theta}{2\,g}"),
        ).arrange(DOWN, aligned_edge=LEFT)
        f_d = VGroup(
            Text("Alcance horizontal (M.U. durante 2tₛ):", font_size=24, color=COR_VX),
            MathTex(r"D = v_{0x}\cdot 2t_s = \frac{v_0^2 \cdot 2\operatorname{sen}\theta\cos\theta}{g} = \frac{v_0^2\,\operatorname{sen} 2\theta}{g}"),
        ).arrange(DOWN, aligned_edge=LEFT)
        formulas = VGroup(f_ts, f_h, f_d).arrange(DOWN, aligned_edge=LEFT, buff=0.45)
        formulas.scale(0.74).to_edge(RIGHT, buff=0.4).shift(UP * 0.7)

        for f in formulas:
            self.play(FadeIn(f[0], shift=DOWN * 0.2))
            self.play(Write(f[1]), run_time=1.8)
            self.wait(0.6)

        caixa_d = SurroundingRectangle(f_d[1][0][-10:], color=YELLOW, buff=0.1)
        self.play(Create(caixa_d))

        # ---------- 6. Exemplo numérico ----------
        exemplo = VGroup(
            MathTex(r"\text{Exemplo: } v_0 = 20\,\text{m/s},\ \theta = 53^\circ,\ g = 10\,\text{m/s}^2", font_size=28),
            MathTex(r"t_s = 1{,}6\,\text{s} \quad h_{\text{máx}} = 12{,}8\,\text{m} \quad D = 38{,}4\,\text{m}", font_size=30, color=YELLOW),
        ).arrange(DOWN, aligned_edge=LEFT).to_corner(DR, buff=0.3)
        self.play(FadeIn(exemplo, shift=DOWN * 0.2))
        self.wait(3)
