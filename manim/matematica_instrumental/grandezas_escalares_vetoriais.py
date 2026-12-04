"""
Grandezas Escalares e Vetoriais
Baseada na aula "01 - Grandezas Escalares e Vetoriais" (Matemática Instrumental).

Renderizar:
    manim -qh manim/matematica_instrumental/grandezas_escalares_vetoriais.py GrandezasEscalaresVetoriais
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
MESA = "#2f7d4f"


class GrandezasEscalaresVetoriais(Ritmo, Scene):
    def construct(self):
        self.camera.background_color = FUNDO

        titulo = VGroup(
            Text("Grandezas", font_size=52, weight=BOLD),
            VGroup(Text("Escalares", font_size=52, weight=BOLD, color=AZUL),
                   Text("&", font_size=52), Text("Vetoriais", font_size=52, weight=BOLD, color=LARANJA)).arrange(RIGHT, buff=0.3),
        ).arrange(DOWN, buff=0.25)
        self.play(Write(titulo))
        self.wait(1)
        self.play(FadeOut(titulo))

        # ================= ESCALARES =================
        sec = Text("Grandezas escalares", font_size=34, color=AZUL).to_edge(UP, buff=0.35)
        self.play(FadeIn(sec))
        TX = -5.7   # termômetro na esquerda
        tubo = RoundedRectangle(width=0.5, height=4.0, corner_radius=0.25, stroke_color=WHITE, fill_color="#1a2638",
                                fill_opacity=1).move_to([TX, 0.3, 0])
        bulbo = Circle(radius=0.48, stroke_color=WHITE, fill_color=VERMELHO, fill_opacity=1).next_to(tubo, DOWN, buff=-0.2)
        nivel = ValueTracker(0.2)
        coluna = always_redraw(lambda: Rectangle(width=0.26, height=3.6 * nivel.get_value(), fill_color=VERMELHO,
                                                 fill_opacity=1, stroke_width=0).move_to(
            tubo.get_bottom() + UP * (0.15 + 1.8 * nivel.get_value())))
        marcas = VGroup(*[Line([TX + 0.3, y, 0], [TX + 0.5, y, 0], color=GREY_B, stroke_width=2)
                          for y in np.linspace(-1.4, 2.0, 9)])
        self.play(FadeIn(tubo), FadeIn(bulbo), FadeIn(marcas))
        self.add(coluna, bulbo)
        self.play(nivel.animate.set_value(0.62), run_time=1.5)

        # lista de exemplos: duas colunas, encostada na direita
        exemplos = ["Temperatura", "Massa", "Tempo", "Energia", "Trabalho", "Potência",
                    "Volume", "Área", "Densidade", "Pressão", "Carga elétrica", "Potencial elétrico"]
        col_a = VGroup(*[Text(e, font_size=24) for e in exemplos[:6]]).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        col_b = VGroup(*[Text(e, font_size=24) for e in exemplos[6:]]).arrange(DOWN, aligned_edge=LEFT, buff=0.16)
        lista = VGroup(col_a, col_b).arrange(RIGHT, buff=0.45, aligned_edge=UP)
        caixa = SurroundingRectangle(lista, color=AZUL, buff=0.25, corner_radius=0.1)
        bloco = VGroup(caixa, lista).to_edge(RIGHT, buff=0.35).shift(DOWN * 0.3)

        # coluna do meio: leitura e frase, sempre entre o termômetro e a lista
        x_esq = tubo.get_right()[0] + 0.9
        x_dir = caixa.get_left()[0] - 0.4
        leitura = VGroup(
            Text("30", font_size=72, weight=BOLD),
            Text("°C", font_size=60, color=AMARELO),
        ).arrange(RIGHT, buff=0.15)
        leitura.move_to([(x_esq + x_dir) / 2, 1.3, 0])
        b_num = Brace(leitura[0], DOWN, color=GREY_B)
        b_un = Brace(leitura[1], DOWN, color=GREY_B)
        t_num = Text("número", font_size=22).next_to(b_num, DOWN, buff=0.1)
        t_un = Text("unidade", font_size=22, color=AMARELO).next_to(b_un, DOWN, buff=0.1)
        self.play(Write(leitura))
        self.play(GrowFromCenter(b_num), GrowFromCenter(b_un), FadeIn(t_num), FadeIn(t_un))
        frase = Text("Bastam um número\ne uma unidade para\nficarem perfeitamente\ncaracterizadas.",
                     font_size=26, color=GREY_A, line_spacing=1.15)
        if frase.width > (x_dir - x_esq):
            frase.scale_to_fit_width(x_dir - x_esq)
        frase.move_to([(x_esq + x_dir) / 2, -1.2, 0])
        self.play(FadeIn(frase))
        self.play(Create(caixa), LaggedStart(*[FadeIn(t, shift=LEFT * 0.2) for t in lista], lag_ratio=0.08), run_time=2)
        self.wait(1.5)
        self.play(FadeOut(Group(*self.mobjects)))

        # ================= VETORIAIS: SINUCA =================
        sec = Text("Grandezas vetoriais", font_size=34, color=LARANJA).to_edge(UP, buff=0.35)
        self.play(FadeIn(sec))
        borda = RoundedRectangle(width=7.4, height=4.4, corner_radius=0.3, fill_color="#6b3f22", fill_opacity=1,
                                 stroke_width=0).move_to([-2.4, -0.4, 0])
        pano = Rectangle(width=6.6, height=3.6, fill_color=MESA, fill_opacity=1, stroke_width=0).move_to(borda)
        cacapas = VGroup(*[Circle(radius=0.17, fill_color=BLACK, fill_opacity=1, stroke_width=0).move_to(
            pano.get_center() + np.array([x * 3.3, y * 1.8, 0])) for x in (-1, 0, 1) for y in (-1, 1)])
        bola = Circle(radius=0.17, fill_color=WHITE, fill_opacity=1, stroke_width=0).move_to(pano.get_center() + LEFT * 0.4)
        self.play(FadeIn(borda), FadeIn(pano), FadeIn(cacapas), FadeIn(bola))

        ang = ValueTracker(0.0)      # direção do taco (rad)
        inten = ValueTracker(20.0)   # N
        sent = ValueTracker(1.0)     # +1 / -1
        K = 0.06

        def dir_vec():
            return np.array([np.cos(ang.get_value()), np.sin(ang.get_value()), 0]) * sent.get_value()

        def taco():
            d = dir_vec()
            fim = bola.get_center() - d * 0.25
            ini = fim - d * 2.9
            return Line(ini, fim, color="#d9b48f", stroke_width=10)

        def seta_f():
            d = dir_vec()
            c = bola.get_center()
            return Arrow(c, c + d * inten.get_value() * K, buff=0, color=AMARELO, stroke_width=7,
                         max_tip_length_to_length_ratio=0.2)

        def reta():
            d = np.array([np.cos(ang.get_value()), np.sin(ang.get_value()), 0])
            c = bola.get_center()
            return DashedLine(c - d * 3.2, c + d * 3.2, color=WHITE, stroke_width=2, dash_length=0.12).set_opacity(0.6)

        o_taco = always_redraw(taco)
        o_seta = always_redraw(seta_f)
        self.play(FadeIn(o_taco))
        self.play(GrowArrow(seta_f()), run_time=0.6)
        self.remove(*[m for m in self.mobjects if isinstance(m, Arrow)])
        self.add(o_seta)

        painel = VGroup(
            Text("intensidade", font_size=24, color=GREY_B),
            always_redraw(lambda: Text(f"{inten.get_value():.0f} N", font_size=48, weight=BOLD).move_to([4.6, 1.3, 0])),
        )
        painel[0].move_to([4.6, 2.1, 0])
        self.play(FadeIn(painel))
        self.wait(0.5)
        self.play(inten.animate.set_value(35), run_time=1.3)
        p1 = Text("Mudou a intensidade (módulo):\no vetor ficou maior.", font_size=22, color=AMARELO,
                  line_spacing=1.1).move_to([4.6, 0.2, 0])
        self.play(FadeIn(p1))
        self.wait(1)

        o_reta = always_redraw(reta)
        self.play(FadeOut(p1), FadeIn(o_reta))
        pergunta = Text("Mesma intensidade.\nA força mudou?", font_size=24, color=AMARELO, line_spacing=1.1).move_to([4.6, 0.2, 0])
        self.play(FadeIn(pergunta))
        self.play(ang.animate.set_value(35 * DEGREES), run_time=1.6)
        lab_dir = Text("Sim! Mudou a DIREÇÃO\n(a reta suporte)", font_size=24, color=VERDE, line_spacing=1.1).move_to([4.6, -0.9, 0])
        self.play(FadeIn(lab_dir))
        self.wait(1)
        self.play(FadeOut(pergunta), FadeOut(lab_dir))
        self.play(ang.animate.set_value(0), run_time=1.0)
        p3 = Text("Mesma direção e\nmesma intensidade...", font_size=24, color=AMARELO, line_spacing=1.1).move_to([4.6, 0.2, 0])
        self.play(FadeIn(p3))
        self.play(sent.animate.set_value(-1), run_time=1.2)
        lab_sen = Text("...mas mudou o SENTIDO\n(para onde aponta a seta)", font_size=24, color=AZUL, line_spacing=1.1).move_to([4.6, -0.9, 0])
        self.play(FadeIn(lab_sen))
        self.wait(1.2)
        self.play(FadeOut(VGroup(p3, lab_sen)))
        resumo = VGroup(
            Text("Uma grandeza vetorial precisa de:", font_size=22, color=GREY_A),
            Text("• direção", font_size=28, color=VERDE),
            Text("• sentido", font_size=28, color=AZUL),
            Text("• intensidade (módulo)", font_size=28, color=AMARELO),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.15).to_edge(RIGHT, buff=0.3).shift(DOWN * 0.6)
        self.play(LaggedStart(*[FadeIn(r, shift=LEFT * 0.2) for r in resumo], lag_ratio=0.3))
        self.wait(1.8)
        self.play(FadeOut(Group(*self.mobjects)))

        # ================= ANATOMIA E NOTAÇÃO =================
        sec = Text("O vetor", font_size=34, color=LARANJA).to_edge(UP, buff=0.35)
        self.play(FadeIn(sec))
        A0 = np.array([-4.7, -0.9, 0])
        A1 = A0 + np.array([4.0, 1.9, 0])
        dvec = (A1 - A0) / np.linalg.norm(A1 - A0)
        n_cima = np.array([-dvec[1], dvec[0], 0])      # normal para cima/esquerda
        n_baixo = -n_cima
        suporte = DashedLine(A0 - dvec * 0.6, A1 + dvec * 0.6, color=GREY_B)
        vet = Arrow(A0, A1, buff=0, color=AMARELO, stroke_width=8, max_tip_length_to_length_ratio=0.12)
        nome = MathTex(r"\vec F", color=AMARELO, font_size=48).move_to(A0 + 0.35 * (A1 - A0) + n_cima * 0.5)
        self.play(Create(suporte), GrowArrow(vet), Write(nome))
        rot = VGroup(
            Text("origem", font_size=24).next_to(A0 - dvec * 0.6, LEFT, buff=0.15),
            Text("extremidade", font_size=24).next_to(A1 + dvec * 0.6, RIGHT, buff=0.15),
            Text("reta suporte = direção", font_size=24, color=VERDE).next_to(A0 - dvec * 0.6, DOWN, buff=0.55).shift(RIGHT * 0.6),
            Text("ponta da seta = sentido", font_size=24, color=AZUL).move_to(A1 + n_cima * 0.85 + LEFT * 1.4),
        )
        bra = BraceBetweenPoints(A0, A1, direction=n_baixo, color=GREY_B)
        t_mod = Text("tamanho ∝ intensidade", font_size=24, color=AMARELO).move_to(bra.get_center() + n_baixo * 0.6 + RIGHT * 1.6)
        for r in rot:
            self.play(FadeIn(r), run_time=0.6)
        self.play(GrowFromCenter(bra), FadeIn(t_mod))
        self.wait(1)

        notas = VGroup(
            Text("Representação do módulo:", font_size=24, color=GREY_A),
            MathTex(r"|\vec F| = 35\,\text{N}", r"\quad \text{ou} \quad", r"F = 35\,\text{N}", font_size=44),
        ).arrange(DOWN, buff=0.25).move_to([3.9, -0.1, 0])
        self.play(FadeIn(notas[0]), Write(notas[1]))
        errado = MathTex(r"\vec F = 35\,\text{N}", font_size=44, color=VERMELHO).next_to(notas, DOWN, buff=0.6)
        risco = Cross(errado, stroke_color=VERMELHO, stroke_width=5, scale_factor=0.8)
        evitar = Text("Evite! Vetor não é igual a número.", font_size=22, color=VERMELHO).next_to(errado, DOWN, buff=0.2)
        self.play(Write(errado))
        self.play(Create(risco), FadeIn(evitar))
        self.wait(2)
        self.play(FadeOut(Group(*self.mobjects)))

        # ================= DICA E CLASSIFICAÇÃO =================
        sec = Text("Escalar ou vetorial?", font_size=34, color=AMARELO).to_edge(UP, buff=0.35)
        self.play(FadeIn(sec))
        dica = VGroup(
            Text("Dica: faça a pergunta", font_size=24, color=GREY_A),
            Text("“Na vertical ou na horizontal? Pra direita ou pra esquerda?”", font_size=26),
            Text("Se fizer sentido, a grandeza é vetorial!", font_size=24, color=AMARELO),
        ).arrange(DOWN, buff=0.15).next_to(sec, DOWN, buff=0.3)
        self.play(FadeIn(dica[0]), Write(dica[1]))
        self.play(FadeIn(dica[2]))

        col_e = VGroup(Text("Escalares", font_size=28, color=AZUL, weight=BOLD))
        col_v = VGroup(Text("Vetoriais", font_size=28, color=LARANJA, weight=BOLD))
        col_e.move_to([-3.4, 0.3, 0])
        col_v.move_to([3.4, 0.3, 0])
        linha = Line([0, 0.6, 0], [0, -2.5, 0], color=GREY_D)
        self.play(FadeIn(col_e), FadeIn(col_v), Create(linha))

        itens = [("massa", "e"), ("força", "v"), ("tempo", "e"), ("velocidade", "v"), ("energia", "e"),
                 ("aceleração", "v"), ("temperatura", "e"), ("deslocamento", "v"), ("trabalho", "e"),
                 ("campo elétrico", "v"), ("calor", "e"), ("impulso", "v"), ("corrente elétrica*", "e"),
                 ("campo magnético", "v")]
        pos = {"e": 0, "v": 0}
        for nome_i, tipo in itens:
            card = Text(nome_i, font_size=22).move_to([0, -2.95, 0])
            card_bg = SurroundingRectangle(card, color=AZUL if tipo == "e" else LARANJA, buff=0.08, corner_radius=0.06)
            g = VGroup(card_bg, card)
            self.play(FadeIn(g, scale=1.2), run_time=0.25)
            i = pos[tipo]
            base_x = -4.6 if tipo == "e" else 2.2
            alvo = np.array([base_x + (i % 2) * 2.5, -0.25 - (i // 2) * 0.55, 0])
            pos[tipo] += 1
            self.play(g.animate.move_to(alvo), run_time=0.45)
        obs = VGroup(
            Text("Lembre: todos os campos (gravitacional, elétrico e magnético) são vetoriais.", font_size=20, color=AMARELO),
            Text("* A corrente elétrica tem sentido, mas é classificada como escalar.", font_size=18, color=GREY_B),
        ).arrange(DOWN, buff=0.1).to_edge(DOWN, buff=0.25)
        self.play(FadeIn(obs))
        self.wait(3)
