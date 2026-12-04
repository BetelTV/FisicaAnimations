"""
Sistema Internacional de Unidades (SI)
Baseada na aula "02 - Sistema Internacional (SI)" (Medidas Físicas).
Atualizada com os prefixos aprovados pela 27ª CGPM (nov. 2022): ronna, quetta, ronto, quecto.

Renderizar:
    manim -qh manim/medidas_fisicas/sistema_internacional.py SistemaInternacional
"""
from manim import *
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent))
from comum import Ritmo

FUNDO = "#0f1724"
AZUL = "#58c4dd"
VERDE = "#83c167"
AMARELO = "#ffd166"
VERMELHO = "#fc6255"


def cartao(grandeza, unidade, simbolo, cor=AZUL, largura=6.3):
    """Cartão largo: símbolo grande | nome da unidade | grandeza (letras legíveis)."""
    caixa = RoundedRectangle(width=largura, height=0.92, corner_radius=0.12,
                             fill_color="#162133", fill_opacity=1, stroke_color=cor, stroke_width=2)
    simb = Text(simbolo, font_size=36, color=cor, weight=BOLD)
    nome = Text(unidade, font_size=28)
    gr = Text(grandeza, font_size=22, color=GREY_B)
    simb.move_to(caixa.get_left() + RIGHT * 0.75)
    nome.next_to(caixa.get_left(), RIGHT, buff=1.5)
    gr.next_to(nome, RIGHT, buff=0.35).align_to(nome, DOWN)
    conteudo = VGroup(simb, nome, gr)
    if gr.get_right()[0] > caixa.get_right()[0] - 0.2:
        excesso = gr.get_right()[0] - (caixa.get_right()[0] - 0.2)
        gr.scale((gr.width - excesso) / gr.width, about_edge=LEFT)
    return VGroup(caixa, conteudo)


def certo_errado(errado, certo, motivo):
    e = Text(errado, font_size=30, color=VERMELHO)
    risco = Line(e.get_left() + LEFT * 0.05, e.get_right() + RIGHT * 0.05, color=VERMELHO, stroke_width=4)
    seta = MathTex(r"\rightarrow", font_size=40)
    c = Text(certo, font_size=30, color=VERDE)
    linha = VGroup(VGroup(e, risco), seta, c).arrange(RIGHT, buff=0.35)
    m = Text(motivo, font_size=19, color=GREY_B).next_to(linha, DOWN, buff=0.12)
    return VGroup(linha, m)


class SistemaInternacional(Ritmo, Scene):
    def construct(self):
        self.camera.background_color = FUNDO

        # ---------- Abertura ----------
        titulo = Text("Sistema Internacional de Unidades", font_size=44, weight=BOLD)
        sigla = Text("SI", font_size=90, color=AMARELO, weight=BOLD).next_to(titulo, UP, buff=0.3)
        legal = Text("Sistema de unidades adotado oficialmente no Brasil", font_size=24,
                     color=GREY_B).next_to(titulo, DOWN, buff=0.35)
        self.play(FadeIn(sigla, scale=1.4), Write(titulo))
        self.play(FadeIn(legal, shift=UP * 0.2))
        self.wait(1.2)
        self.play(FadeOut(VGroup(sigla, legal)), titulo.animate.scale(0.55).to_edge(UP, buff=0.3))

        # ---------- 7 grandezas fundamentais ----------
        sub = Text("7 grandezas fundamentais", font_size=30, color=AMARELO).next_to(titulo, DOWN, buff=0.25)
        self.play(FadeIn(sub))
        fund = [
            ("Comprimento", "metro", "m"), ("Massa", "quilograma", "kg"), ("Tempo", "segundo", "s"),
            ("Corrente elétrica", "ampère", "A"), ("Temperatura", "kelvin", "K"),
            ("Intensidade luminosa", "candela", "cd"), ("Quantidade de matéria", "mol", "mol"),
        ]
        cards = VGroup(*[cartao(*f) for f in fund])
        col1 = VGroup(*cards[:4]).arrange(DOWN, buff=0.2)
        col2 = VGroup(*cards[4:]).arrange(DOWN, buff=0.2)
        grade = VGroup(col1, col2).arrange(RIGHT, buff=0.35, aligned_edge=UP).next_to(sub, DOWN, buff=0.35)
        if grade.width > 13.4:
            grade.scale_to_fit_width(13.4)
        self.play(LaggedStart(*[FadeIn(c, shift=UP * 0.3) for c in cards], lag_ratio=0.18), run_time=3)
        obs = Text("Todas as outras unidades são construídas a partir destas.", font_size=22,
                   color=GREY_A).to_edge(DOWN, buff=0.5)
        self.play(FadeIn(obs))
        self.wait(2)

        # ---------- Grandezas derivadas ----------
        sub2 = Text("Grandezas derivadas", font_size=30, color=AMARELO).move_to(sub)
        m_card, kg_card, s_card = cards[0].copy(), cards[1].copy(), cards[2].copy()
        self.play(FadeOut(VGroup(*cards[3:])), FadeOut(obs), Transform(sub, sub2),
                  *[FadeOut(c) for c in cards[:3]])
        base = VGroup(m_card, kg_card, s_card)
        for c in base:
            c.scale(0.58)
        base.arrange(RIGHT, buff=0.4).next_to(sub, DOWN, buff=0.35)
        self.play(FadeIn(base))

        derivadas = [
            (r"\text{velocidade} = \frac{\text{comprimento}}{\text{tempo}}", r"\frac{\text{m}}{\text{s}} = \text{m/s}"),
            (r"\text{aceleração} = \frac{\text{velocidade}}{\text{tempo}}", r"\frac{\text{m/s}}{\text{s}} = \text{m/s}^2"),
            (r"\text{força} = \text{massa} \times \text{aceleração}", r"\text{kg}\cdot\text{m/s}^2 = \text{N}\ (\text{newton})"),
            (r"\text{trabalho} = \text{força} \times \text{deslocamento}", r"\text{N}\cdot\text{m} = \text{J}\ (\text{joule})"),
            (r"\text{potência} = \frac{\text{trabalho}}{\text{tempo}}", r"\frac{\text{J}}{\text{s}} = \text{W}\ (\text{watt})"),
        ]
        linhas = VGroup()
        for g, u in derivadas:
            a = MathTex(g, font_size=34)
            b = MathTex(u, font_size=34, color=AZUL)
            seta = MathTex(r"\Rightarrow", font_size=34)
            linhas.add(VGroup(a, seta, b))
        for ln in linhas:
            ln[0].move_to(LEFT * 2.6)
            ln[1].next_to(ln[0], RIGHT, buff=0.35)
            ln[2].next_to(ln[1], RIGHT, buff=0.35)
        linhas.arrange(DOWN, buff=0.28, aligned_edge=LEFT).next_to(base, DOWN, buff=0.4)
        if linhas.width > 13:
            linhas.scale_to_fit_width(13)
        for ln in linhas:
            self.play(Write(ln[0]), run_time=1.1)
            self.play(FadeIn(ln[1]), Write(ln[2]), run_time=0.9)
        self.wait(2)
        self.play(FadeOut(VGroup(linhas, base, sub)))

        # ---------- Prefixos ----------
        sub = Text("Prefixos do SI", font_size=30, color=AMARELO).next_to(titulo, DOWN, buff=0.25)
        self.play(FadeIn(sub))
        prefixos = [
            ("giga", "G", "10^{9}"), ("mega", "M", "10^{6}"), ("quilo", "k", "10^{3}"),
            ("—", "", "10^{0} = 1"),
            ("mili", "m", "10^{-3}"), ("micro", r"\mu", "10^{-6}"), ("nano", "n", "10^{-9}"),
        ]
        degraus = VGroup()
        for i, (nome, simb, fator) in enumerate(prefixos):
            cor = AZUL if i < 3 else (WHITE if i == 3 else VERDE)
            caixa = RoundedRectangle(width=4.6, height=0.62, corner_radius=0.08, fill_color="#162133",
                                     fill_opacity=1, stroke_color=cor, stroke_width=2)
            t_nome = Text(nome if nome != "—" else "unidade", font_size=22, color=cor)
            t_simb = MathTex(r"\mathrm{" + simb + "}" if simb and simb != r"\mu" else simb, font_size=30, color=cor) if simb else MathTex(r"\ ", font_size=30)
            t_fat = MathTex(fator, font_size=30)
            t_nome.move_to(caixa.get_left() + RIGHT * 0.9)
            t_simb.move_to(caixa.get_center() + RIGHT * 0.1)
            t_fat.move_to(caixa.get_right() + LEFT * 0.95)
            degraus.add(VGroup(caixa, t_nome, t_simb, t_fat))
        degraus.arrange(DOWN, buff=0.12).next_to(sub, DOWN, buff=0.3).to_edge(LEFT, buff=0.8)
        setas = VGroup()
        for i in range(len(degraus) - 1):
            a = degraus[i].get_right() + RIGHT * 0.2
            b = degraus[i + 1].get_right() + RIGHT * 0.2
            setas.add(CurvedArrow(a, b, angle=-PI / 2, color=GREY_B, stroke_width=2, tip_length=0.12))
        lab_seta = MathTex(r"\text{o fator diminui } \div 10^{3}\ \text{a cada degrau}", font_size=26, color=GREY_B).next_to(degraus, DOWN, buff=0.2)
        self.play(LaggedStart(*[FadeIn(d, shift=RIGHT * 0.3) for d in degraus], lag_ratio=0.15), run_time=2.4)
        self.play(Create(setas), FadeIn(lab_seta))

        exs = VGroup(
            MathTex(r"5\ \text{km} = 5 \times 10^{3}\ \text{m} = 5\,000\ \text{m}", font_size=34),
            MathTex(r"2{,}5\ \text{mg} = 2{,}5 \times 10^{-3}\ \text{g}", font_size=34),
            MathTex(r"500\ \text{nm} = 500 \times 10^{-9}\ \text{m} = 5 \times 10^{-7}\ \text{m}", font_size=34),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.35).to_edge(RIGHT, buff=0.5).shift(DOWN * 0.3)
        novo = VGroup(
            Text("Novidade (2022): o SI ganhou 4 prefixos", font_size=21, color=AMARELO),
            MathTex(r"\text{quetta (Q)} = 10^{30} \quad \text{ronna (R)} = 10^{27}", font_size=28),
            MathTex(r"\text{ronto (r)} = 10^{-27} \quad \text{quecto (q)} = 10^{-30}", font_size=28),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.12)
        caixa_novo = SurroundingRectangle(novo, color=AMARELO, buff=0.18, corner_radius=0.1)
        bloco_novo = VGroup(caixa_novo, novo)
        coluna = VGroup(exs, bloco_novo).arrange(DOWN, aligned_edge=LEFT, buff=0.6)
        largura_max = 7.1 - (setas.get_right()[0] + 0.5)
        if coluna.width > largura_max:
            coluna.scale_to_fit_width(largura_max)
        coluna.next_to(setas, RIGHT, buff=0.5).align_to(degraus, UP)
        for e in exs:
            self.play(Write(e), run_time=1.3)
            self.wait(0.4)
        self.play(Create(caixa_novo), FadeIn(novo))
        self.wait(2.5)
        self.play(FadeOut(VGroup(degraus, setas, lab_seta, exs, bloco_novo, sub)))

        # ---------- Regras: certo ou errado ----------
        sub = Text("Escrevendo certo", font_size=30, color=AMARELO).next_to(titulo, DOWN, buff=0.25)
        self.play(FadeIn(sub))
        regras = [
            ("10 kgs", "10 kg", "Símbolos nunca vão para o plural"),
            ("5 Km", "5 km", "Símbolos em minúscula, exceto nomes de pessoas (N, W, Pa, V...)"),
            ("Newton", "newton (N)", "Nomes de unidades sempre com inicial minúscula"),
            ("5 mμm", "5 nm", "Não misture prefixos"),
            ("quilômetro/h", "km/h", "Não misture nome por extenso com símbolo"),
            ("1 μkg", "1 mg", "Prefixos de massa vão no grama, não no quilograma"),
            ("metros por segundos", "metros por segundo", "O denominador não recebe \"s\""),
            ("hertzs", "hertz", "Unidades terminadas em s, x ou z não mudam no plural"),
        ]
        blocos = [certo_errado(*r) for r in regras]
        for i in range(0, len(blocos), 4):
            grupo = VGroup(*blocos[i:i + 4]).arrange(DOWN, buff=0.45).next_to(sub, DOWN, buff=0.45)
            if grupo.width > 13:
                grupo.scale_to_fit_width(13)
            for b in grupo:
                self.play(FadeIn(b[0][0]), run_time=0.5)
                self.play(Create(b[0][0][1]), FadeIn(b[0][1]), FadeIn(b[0][2], shift=LEFT * 0.2), run_time=0.8)
                self.play(FadeIn(b[1]), run_time=0.5)
                self.wait(0.5)
            self.wait(1.5)
            self.play(FadeOut(grupo))

        fim = VGroup(
            Text("Unidade certa, escrita certa:", font_size=32),
            Text("a linguagem comum da ciência no mundo todo.", font_size=32, color=AMARELO),
        ).arrange(DOWN)
        self.play(FadeOut(sub), FadeIn(fim, shift=UP * 0.2))
        self.wait(2.5)
