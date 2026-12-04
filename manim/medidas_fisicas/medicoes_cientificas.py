"""
Medições Científicas — algarismos significativos, incerteza e ordem de grandeza
Baseada na aula "01 - Medições Científicas" (Medidas Físicas).

Renderizar:
    manim -qh manim/medidas_fisicas/medicoes_cientificas.py MedicoesCientificas
"""
from manim import *
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from comum import Ritmo
import numpy as np

FUNDO = "#0f1724"
COR_CERTO = WHITE
COR_DUVIDOSO = RED_C
COR_FAIXA = YELLOW
ESC = 3.0            # 1 cm -> 3 unidades de tela
L_OBJ = 1.73         # comprimento do objeto em cm
X0 = -5.2            # posição do zero da régua


def regua(divisao="cm", y=0.0, comp=3.4):
    """Régua desenhada com marcações de cm ou de mm."""
    corpo = RoundedRectangle(width=comp * ESC + 0.9, height=0.85, corner_radius=0.06,
                             fill_color="#c9ced6", fill_opacity=1, stroke_width=0)
    corpo.move_to([X0 + comp * ESC / 2 + 0.2, y - 0.425, 0])
    marcas = VGroup()
    nums = VGroup()
    passos = int(comp * 10) if divisao == "mm" else int(comp)
    for i in range(passos + 1):
        x = X0 + (i / 10 if divisao == "mm" else i) * ESC
        if divisao == "mm":
            alt = 0.42 if i % 10 == 0 else (0.28 if i % 5 == 0 else 0.17)
        else:
            alt = 0.42
        marcas.add(Line([x, y, 0], [x, y - alt, 0], color="#1b2433", stroke_width=2.5))
        if divisao == "cm" or i % 10 == 0:
            n = i // 10 if divisao == "mm" else i
            rotulo = str(n * 10) if divisao == "mm" else str(n)
            nums.add(Text(rotulo, font_size=20, color="#1b2433").move_to([x, y - 0.62, 0]))
    unidade = Text(divisao, font_size=20, color="#1b2433", weight=BOLD).move_to(
        [X0 + comp * ESC + 0.2, y - 0.62, 0])
    return VGroup(corpo, marcas, nums, unidade)


def objeto(y):
    peca = RoundedRectangle(width=L_OBJ * ESC, height=0.5, corner_radius=0.12,
                            fill_color=GOLD_D, fill_opacity=1, stroke_color=GOLD_A, stroke_width=2)
    peca.move_to([X0 + L_OBJ * ESC / 2, y + 0.3, 0])
    return peca


class MedicoesCientificas(Ritmo, MovingCameraScene):
    def construct(self):
        self.camera.background_color = FUNDO
        frame = self.camera.frame

        # ---------- Abertura ----------
        titulo = Text("Medições Científicas", font_size=50, weight=BOLD)
        topicos = VGroup(
            Text("1. Algarismos significativos", font_size=28),
            Text("2. Erro ou incerteza", font_size=28),
            Text("3. Ordem de grandeza", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT).next_to(titulo, DOWN, buff=0.6)
        self.play(Write(titulo))
        self.play(LaggedStart(*[FadeIn(t, shift=RIGHT * 0.3) for t in topicos], lag_ratio=0.3))
        self.wait(1)
        self.play(FadeOut(topicos), titulo.animate.scale(0.55).to_corner(UL))

        # =====================================================
        # 1. ALGARISMOS SIGNIFICATIVOS
        # =====================================================
        sec = Text("Algarismos significativos", font_size=30, color=BLUE_B).to_edge(UP, buff=0.35)
        self.play(FadeOut(titulo), FadeIn(sec))

        y_reg = 0.6
        peca = objeto(y_reg)
        r1 = regua("cm", y_reg)
        lab_r1 = Text("Régua 1 — dividida em centímetros", font_size=22, color=GREY_B).next_to(r1, DOWN, buff=0.15)
        self.play(FadeIn(r1, shift=UP * 0.3), Write(lab_r1))
        self.play(FadeIn(peca, shift=DOWN * 0.3))
        self.wait(0.5)

        # Zoom na ponta do objeto
        ponta = np.array([X0 + L_OBJ * ESC, y_reg, 0])
        self.play(FadeOut(lab_r1))
        self.play(frame.animate.scale(0.38).move_to(ponta + DOWN * 0.15), run_time=1.6)
        # seta por baixo da régua, apontando para o número 1 (não atravessa a peça)
        seta_ok = Arrow([X0 + ESC + 0.45, y_reg - 1.1, 0], [X0 + ESC + 0.06, y_reg - 0.74, 0], buff=0.02,
                        color=GREEN_C, stroke_width=3, max_tip_length_to_length_ratio=0.2)
        txt_ok = Text("passou do 1: certeza", font_size=12, color=GREEN_C).next_to(seta_ok.get_start(), DOWN, buff=0.04).shift(RIGHT * 0.35)
        txt_est = Text("entre 1 e 2...\nuns 7 décimos?", font_size=12, color=COR_DUVIDOSO, line_spacing=1.0).next_to(ponta + UP * 0.55, RIGHT, buff=0.15)
        self.play(GrowArrow(seta_ok), FadeIn(txt_ok))
        self.play(FadeIn(txt_est))
        self.wait(1.2)
        self.play(frame.animate.scale(1 / 0.38).move_to(ORIGIN), FadeOut(seta_ok), FadeOut(txt_ok), FadeOut(txt_est), run_time=1.4)
        self.play(FadeIn(lab_r1))

        leitura1 = MathTex("d", "=", "1", "{,}", "7", r"\,\text{cm}", font_size=48)
        leitura1[2].set_color(COR_CERTO)
        leitura1[4].set_color(COR_DUVIDOSO)
        leitura1.move_to([3.6, 2.0, 0])
        self.play(Write(leitura1))
        b1 = Brace(VGroup(leitura1[2], leitura1[4]), DOWN, color=GREY_B)
        t1 = Text("2 algarismos significativos", font_size=22).next_to(b1, DOWN, buff=0.1)
        legenda = VGroup(
            Text("■ certo", font_size=20, color=COR_CERTO),
            Text("■ duvidoso (estimado), mas significativo!", font_size=20, color=COR_DUVIDOSO),
        ).arrange(DOWN, aligned_edge=LEFT).move_to([-3.4, -1.55, 0])
        self.play(GrowFromCenter(b1), Write(t1), FadeIn(legenda))
        self.wait(1.5)

        # Troca pela régua milimetrada
        r2 = regua("mm", y_reg)
        lab_r2 = Text("Régua 2 — dividida em milímetros", font_size=22, color=GREY_B).next_to(r2, DOWN, buff=0.15)
        self.play(FadeOut(VGroup(leitura1, b1, t1)), Transform(r1, r2), Transform(lab_r1, lab_r2))
        self.bring_to_front(peca)

        self.play(FadeOut(lab_r1))
        self.play(frame.animate.scale(0.38).move_to(ponta + DOWN * 0.15), run_time=1.6)
        txt_ok2 = Text("17 mm: certeza", font_size=12, color=GREEN_C).next_to(ponta + DOWN * 0.95, LEFT, buff=0.2)
        txt_est2 = Text("+ uns 3 décimos\nde mm (estimado)", font_size=12, color=COR_DUVIDOSO, line_spacing=1.0).next_to(ponta + UP * 0.55, RIGHT, buff=0.15)
        self.play(FadeIn(txt_ok2))
        self.play(FadeIn(txt_est2))
        self.wait(1.2)
        self.play(frame.animate.scale(1 / 0.38).move_to(ORIGIN), FadeOut(txt_ok2), FadeOut(txt_est2), run_time=1.4)
        self.play(FadeIn(lab_r1))

        leitura2 = MathTex("d", "=", "1", "7", "{,}", "3", r"\,\text{mm}", font_size=48)
        leitura2[2].set_color(COR_CERTO)
        leitura2[3].set_color(COR_CERTO)
        leitura2[5].set_color(COR_DUVIDOSO)
        leitura2.move_to([3.6, 2.0, 0])
        b2 = Brace(VGroup(leitura2[2], leitura2[5]), DOWN, color=GREY_B)
        t2 = Text("3 algarismos significativos", font_size=22).next_to(b2, DOWN, buff=0.1)
        self.play(Write(leitura2))
        self.play(GrowFromCenter(b2), Write(t2))
        conclusao = Text("Régua 2 é mais precisa: mais algarismos significativos",
                         font_size=26, color=YELLOW).to_edge(DOWN, buff=0.6)
        self.play(FadeIn(conclusao, shift=UP * 0.2))
        self.wait(2)
        self.play(FadeOut(VGroup(leitura2, b2, t2, conclusao, legenda, r1, lab_r1, peca, sec)))

        # =====================================================
        # 2. ERRO OU INCERTEZA
        # =====================================================
        sec = Text("Erro ou incerteza", font_size=30, color=BLUE_B).to_edge(UP, buff=0.35)
        regra = Text("Incerteza = metade da menor divisão do instrumento",
                     font_size=24, color=GREY_A).next_to(sec, DOWN, buff=0.2)
        self.play(FadeIn(sec), Write(regra))

        ya, yb = 1.7, -0.9
        ra = regua("cm", ya)
        rb = regua("mm", yb)
        pa, pb = objeto(ya), objeto(yb)
        self.play(FadeIn(ra), FadeIn(rb), FadeIn(pa), FadeIn(pb))

        def faixa(y, c, delta):
            x1, x2 = X0 + (c - delta) * ESC, X0 + (c + delta) * ESC
            ret = Rectangle(width=x2 - x1, height=1.2, fill_color=COR_FAIXA, fill_opacity=0.28,
                            stroke_color=COR_FAIXA, stroke_width=2).move_to([(x1 + x2) / 2, y - 0.05, 0])
            return ret

        fa = faixa(ya, 1.7, 0.5)
        fb = faixa(yb, 1.73, 0.05)
        ia = MathTex(r"d = (1{,}7 \pm 0{,}5)\,\text{cm}", font_size=34).move_to([-2.6, ya - 1.35, 0])
        ia2 = MathTex(r"1{,}2\,\text{cm} \le d \le 2{,}2\,\text{cm}", font_size=30, color=GREY_A).next_to(ia, RIGHT, buff=0.8)
        ib = MathTex(r"d = (17{,}3 \pm 0{,}5)\,\text{mm}", font_size=34).move_to([-2.6, yb - 1.35, 0])
        ib2 = MathTex(r"16{,}8\,\text{mm} \le d \le 17{,}8\,\text{mm}", font_size=30, color=GREY_A).next_to(ib, RIGHT, buff=0.8)

        self.play(FadeIn(fa), Write(ia))
        self.play(Write(ia2))
        self.wait(0.8)
        self.play(FadeIn(fb), Write(ib))
        self.play(Write(ib2))
        intervalo = Text("intervalo de confiabilidade: o valor verdadeiro está dentro da faixa",
                         font_size=21, color=COR_FAIXA).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(intervalo))
        precisao = Text("faixa menor = maior precisão", font_size=26, color=YELLOW).to_edge(DOWN, buff=0.7)
        self.play(Indicate(fb, color=YELLOW, scale_factor=1.3), FadeIn(precisao))
        self.wait(2.2)
        self.play(FadeOut(Group(*self.mobjects)))

        # =====================================================
        # 3. ORDEM DE GRANDEZA
        # =====================================================
        sec = Text("Ordem de grandeza (O.G.)", font_size=30, color=BLUE_B).to_edge(UP, buff=0.35)
        defin = Text("É a potência de 10 mais próxima do valor da medida",
                     font_size=24, color=GREY_A).next_to(sec, DOWN, buff=0.2)
        self.play(FadeIn(sec), Write(defin))

        nc = MathTex(r"\text{medida} = m \times 10^{n}", r"\qquad 1 \le m < 10", font_size=38).next_to(defin, DOWN, buff=0.35)
        self.play(Write(nc))

        # Escala logarítmica entre 10^n e 10^(n+1)
        XL, XR, YE = -5.5, 5.5, -0.9
        def xlog(v):
            return XL + (XR - XL) * np.log10(v)
        eixo = Line([XL, YE, 0], [XR, YE, 0], color=GREY_B, stroke_width=3)
        ticks = VGroup()
        for v in range(1, 11):
            alt = 0.25 if v in (1, 10) else 0.14
            ticks.add(Line([xlog(v), YE - alt, 0], [xlog(v), YE + alt, 0], color=GREY_B))
            if v < 10:
                ticks.add(MathTex(str(v), font_size=26, color=GREY_B).move_to([xlog(v), YE - 0.45, 0]))
        e1 = MathTex(r"10^{n}", font_size=34).move_to([XL, YE + 0.55, 0])
        e2 = MathTex(r"10^{n+1}", font_size=34).move_to([XR, YE + 0.55, 0])
        self.play(Create(eixo), FadeIn(ticks), Write(e1), Write(e2))

        meio = xlog(np.sqrt(10))
        linha_meio = DashedLine([meio, YE - 0.6, 0], [meio, YE + 1.2, 0], color=YELLOW)
        lab_meio = MathTex(r"\sqrt{1 \times 10} \approx 3{,}16", font_size=34, color=YELLOW).next_to(linha_meio, UP, buff=0.1)
        expl = Text("ponto do meio entre 1 e 10 (média geométrica)", font_size=20, color=YELLOW).next_to(lab_meio, UP, buff=0.08)
        self.play(Create(linha_meio), Write(lab_meio), FadeIn(expl))

        esq = Rectangle(width=meio - XL, height=0.5, fill_color=BLUE_D, fill_opacity=0.35, stroke_width=0).move_to([(XL + meio) / 2, YE - 1.15, 0])
        dirr = Rectangle(width=XR - meio, height=0.5, fill_color=GREEN_D, fill_opacity=0.35, stroke_width=0).move_to([(meio + XR) / 2, YE - 1.15, 0])
        t_esq = MathTex(r"m < 3{,}16 \Rightarrow \text{O.G.} = 10^{n}", font_size=28).move_to(esq)
        t_dir = MathTex(r"m \ge 3{,}16 \Rightarrow \text{O.G.} = 10^{n+1}", font_size=28).move_to(dirr)
        self.play(FadeIn(esq), Write(t_esq))
        self.play(FadeIn(dirr), Write(t_dir))
        self.wait(1)

        exemplos = [
            (r"\text{Luz no vácuo: } c \approx 300\,000\,000\,\text{m/s} = 3 \times 10^{8}\,\text{m/s}", 3.0, r"\text{O.G.} = 10^{8}\,\text{m/s}", BLUE_C),
            (r"\text{Som no ar: } v \approx 340\,\text{m/s} = 3{,}4 \times 10^{2}\,\text{m/s}", 3.4, r"\text{O.G.} = 10^{3}\,\text{m/s}", GREEN_C),
        ]
        bola = Dot([XL, YE, 0], radius=0.14, color=RED_C)
        self.add(bola)
        for tex, m, og, cor in exemplos:
            ex = MathTex(tex, font_size=32).to_edge(DOWN, buff=1.0)
            res = MathTex(og, font_size=40, color=cor).to_edge(DOWN, buff=0.3)
            caixa = SurroundingRectangle(res, color=cor, buff=0.12, corner_radius=0.08)
            self.play(Write(ex))
            self.play(bola.animate.move_to([xlog(m), YE, 0]), run_time=1.5)
            lado = Text("antes de 3,16" if m < np.sqrt(10) else "depois de 3,16",
                        font_size=20, color=cor).next_to(bola, UL if m < np.sqrt(10) else UR, buff=0.12)
            self.play(FadeIn(lado))
            self.play(Write(res), Create(caixa))
            self.wait(1.6)
            self.play(FadeOut(VGroup(ex, res, caixa, lado)))

        fim = Text("Repare: 3,4 está bem pertinho de 3,16 — mas já passou!",
                   font_size=24, color=YELLOW).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(fim))
        self.wait(2.5)
