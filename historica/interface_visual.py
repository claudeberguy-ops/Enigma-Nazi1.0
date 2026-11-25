
import tkinter as tk
from tkinter import ttk, messagebox

from rotors import EnigmaRotors


class EnigmaVisual:

    def __init__(self, root):
        self.root = root
        self.root.title("Enigma I - Máquina Histórica")
        self.root.geometry("1100x1050")
        self.root.minsize(1000, 950)
        self.root.configure(bg="#25221d")

        self.maquina = None
        self.caracteres = []
        self.indice = 0
        self.resultado_atual = ""
        self.processando = False

        self.lampadas = {}
        self.visores = {}
        self.teclas = []

        self.criar_interface()

    def criar_interface(self):

        self.canvas = tk.Canvas(
            self.root,
            width=1100,
            height=1050,
            bg="#25221d",
            highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True)

        c = self.canvas

        # FUNDO E CAIXA DE MADEIRA
        c.create_rectangle(
            120, 25, 980, 1020,
            fill="#5c361e",
            outline="#d1a15d",
            width=8
        )

        c.create_rectangle(
            132, 37, 968, 1008,
            fill="#93613a",
            outline="#422718",
            width=5
        )

        # DETALHES DA MADEIRA
        for y in range(50, 990, 45):
            c.create_line(
                145, y, 955, y,
                fill="#a87548",
                width=1
            )

        # TAMPA SUPERIOR
        c.create_polygon(
            170, 65,
            930, 65,
            905, 260,
            195, 260,
            fill="#714426",
            outline="#d5ad70",
            width=6
        )

        # PAINEL VERDE
        c.create_polygon(
            235, 85,
            865, 85,
            850, 220,
            250, 220,
            fill="#183b2c",
            outline="#b18a51",
            width=6
        )

        c.create_text(
            550, 115,
            text="ENIGMA I",
            font=("Georgia", 28, "bold"),
            fill="#d6bb82"
        )

        c.create_text(
            550, 150,
            text="CHIFFRIERMASCHINE",
            font=("Georgia", 10),
            fill="#c5b58c"
        )

        c.create_text(
            550, 190,
            text="GERMAN MILITARY ENIGMA",
            font=("Georgia", 9),
            fill="#a9a17d"
        )

        # PLACA DE IDENTIFICAÇÃO
        c.create_rectangle(
            320, 230, 780, 285,
            fill="#d2c5a4",
            outline="#493a28",
            width=4
        )

        c.create_text(
            550, 250,
            text="ROTOR MACHINE",
            font=("Georgia", 13, "bold"),
            fill="#35291c"
        )

        c.create_text(
            550, 269,
            text="HISTORICAL ENIGMA SIMULATOR",
            font=("Arial", 8),
            fill="#493a28"
        )

        # PAINEL DOS ROTORES
        c.create_polygon(
            235, 300,
            865, 300,
            850, 415,
            250, 415,
            fill="#252722",
            outline="#d2b17a",
            width=6
        )

        c.create_text(
            550, 315,
            text="ROTOR DISPLAY",
            font=("Georgia", 11, "bold"),
            fill="#d6bb82"
        )

        nomes = ["I", "II", "III"]
        centros = [400, 550, 700]

        for nome, x in zip(nomes, centros):

            c.create_rectangle(
                x - 53, 335, x + 53, 405,
                fill="#111410",
                outline="#a18a5c",
                width=3
            )

            c.create_text(
                x, 346,
                text=f"ROTOR {nome}",
                font=("Arial", 8, "bold"),
                fill="#d6bb82"
            )

            visor = c.create_text(
                x, 378,
                text="A",
                font=("Courier New", 27, "bold"),
                fill="#f0e5c8"
            )

            self.visores[nome] = visor

        # PAINEL DE LÂMPADAS
        c.create_polygon(
            210, 435,
            890, 435,
            870, 625,
            230, 625,
            fill="#252525",
            outline="#d2b17a",
            width=7
        )

        c.create_text(
            550, 452,
            text="LAMPENFELD",
            font=("Georgia", 12, "bold"),
            fill="#d6bb82"
        )

        linhas = [
            ("QWERTZUIO", 550),
            ("ASDFGHJKL", 550),
            ("PYXCVBNM", 550)
        ]

        posicoes_lampadas = [480, 525, 570]

        for (linha, _), y in zip(linhas, posicoes_lampadas):

            largura = len(linha) * 48
            inicio = 550 - largura / 2 + 24

            for i, letra in enumerate(linha):

                x = inicio + i * 48

                c.create_oval(
                    x - 16, y - 16,
                    x + 16, y + 16,
                    fill="#171717",
                    outline="#77715f",
                    width=3
                )

                texto = c.create_text(
                    x, y,
                    text=letra,
                    font=("Georgia", 11, "bold"),
                    fill="#c5b58c"
                )

                self.lampadas[letra] = (x, y, texto)

        # TECLADO FÍSICO
        c.create_polygon(
            185, 650,
            915, 650,
            890, 855,
            210, 855,
            fill="#29231d",
            outline="#d2b17a",
            width=7
        )

        c.create_text(
            550, 670,
            text="TASTATUR",
            font=("Georgia", 12, "bold"),
            fill="#d6bb82"
        )

        linhas_teclado = [
            "QWERTZUIO",
            "ASDFGHJKL",
            "PYXCVBNM"
        ]

        ys = [715, 770, 825]

        for linha, y in zip(linhas_teclado, ys):

            largura = len(linha) * 57
            inicio = 550 - largura / 2 + 28

            for i, letra in enumerate(linha):

                x = inicio + i * 57

                c.create_oval(
                    x - 23, y - 23,
                    x + 23, y + 23,
                    fill="#947347",
                    outline="#d8c08f",
                    width=4
                )

                c.create_oval(
                    x - 17, y - 17,
                    x + 17, y + 17,
                    fill="#c4a36c",
                    outline="#725333",
                    width=2
                )

                c.create_text(
                    x, y,
                    text=letra,
                    font=("Georgia", 13, "bold"),
                    fill="#211b15"
                )

                c.tag_bind(
                    c.find_all()[-1],
                    "<Button-1>",
                    lambda evento, l=letra: self.adicionar_letra(l)
                )

                # Área de clique da tecla
                tecla_area = c.create_oval(
                    x - 23, y - 23,
                    x + 23, y + 23,
                    outline="",
                    fill=""
                )

                c.tag_bind(
                    tecla_area,
                    "<Button-1>",
                    lambda evento, l=letra: self.adicionar_letra(l)
                )

        # ÁREA DE CONTROLES INFERIOR
        c.create_rectangle(
            220, 870, 880, 985,
            fill="#3b2b20",
            outline="#d2b17a",
            width=5
        )

        c.create_text(
            550, 883,
            text="CONTROLES DA MÁQUINA",
            font=("Georgia", 10, "bold"),
            fill="#d6bb82"
        )

        # CONFIGURAÇÃO
        c.create_text(
            300, 910,
            text="Rotores",
            fill="#e5d5ad",
            font=("Arial", 9)
        )

        self.ordem = ttk.Combobox(
            self.root,
            values=[
                "I II III",
                "I III II",
                "II I III",
                "II III I",
                "III I II",
                "III II I"
            ],
            state="readonly",
            width=12
        )
        self.ordem.set("I II III")

        self.canvas.create_window(
            300, 933,
            window=self.ordem
        )

        c.create_text(
            430, 910,
            text="Posições",
            fill="#e5d5ad",
            font=("Arial", 9)
        )

        self.posicao_inicial = tk.Entry(
            self.root,
            width=9,
            justify="center"
        )
        self.posicao_inicial.insert(0, "AAA")

        c.create_window(
            430, 933,
            window=self.posicao_inicial
        )

        c.create_text(
            535, 910,
            text="Anéis",
            fill="#e5d5ad",
            font=("Arial", 9)
        )

        self.aneis = tk.Entry(
            self.root,
            width=8,
            justify="center"
        )
        self.aneis.insert(0, "AAA")

        c.create_window(
            535, 933,
            window=self.aneis
        )

        c.create_text(
            640, 910,
            text="Plugboard",
            fill="#e5d5ad",
            font=("Arial", 9)
        )

        self.plugboard = tk.Entry(
            self.root,
            width=12,
            justify="center"
        )

        c.create_window(
            640, 933,
            window=self.plugboard
        )

        # ENTRADA E RESULTADO
        c.create_text(
            770, 910,
            text="Mensagem / Resultado",
            fill="#e5d5ad",
            font=("Arial", 8)
        )

        self.mensagem = tk.Entry(
            self.root,
            width=25,
            font=("Courier New", 9)
        )

        self.canvas.create_window(
            770, 930,
            window=self.mensagem
        )

        # BOTÕES
        self.botao_criptografar = tk.Button(
            self.root,
            text="CIFRAR",
            bg="#b99a64",
            command=self.processar
        )

        self.canvas.create_window(
            320, 970,
            window=self.botao_criptografar
        )

        self.botao_descriptografar = tk.Button(
            self.root,
            text="DECIFRAR",
            bg="#b99a64",
            command=self.processar
        )

        self.canvas.create_window(
            430, 970,
            window=self.botao_descriptografar
        )

        self.botao_limpar = tk.Button(
            self.root,
            text="LIMPAR",
            bg="#d1c4a5",
            command=self.limpar
        )

        self.canvas.create_window(
            530, 970,
            window=self.botao_limpar
        )

        # RESULTADO
        self.saida = tk.Entry(
            self.root,
            width=35,
            font=("Courier New", 10, "bold"),
            bg="#e4dcc8",
            fg="#172b19"
        )

        self.canvas.create_window(
            730, 970,
            window=self.saida
        )

        self.status = c.create_text(
            550, 995,
            text="MÁQUINA AGUARDANDO OPERAÇÃO",
            font=("Courier New", 9, "bold"),
            fill="#e5d5ad"
        )

    def adicionar_letra(self, letra):

        if self.processando:
            return

        self.mensagem.insert(tk.END, letra)

    def apagar_lampadas(self):

        for x, y, texto in self.lampadas.values():

            self.canvas.itemconfig(
                texto,
                fill="#c5b58c"
            )

    def acender_lampada(self, letra):

        self.apagar_lampadas()

        if letra in self.lampadas:

            x, y, texto = self.lampadas[letra]

            self.canvas.itemconfig(
                texto,
                fill="#ffdf55"
            )

    def atualizar_rotores(self):

        posicoes = self.maquina.get_positions()

        for nome, letra in zip(
            ["I", "II", "III"],
            posicoes
        ):

            self.canvas.itemconfig(
                self.visores[nome],
                text=letra
            )

    def definir_estado_botoes(self, estado):

        self.botao_criptografar.config(state=estado)
        self.botao_descriptografar.config(state=estado)
        self.botao_limpar.config(state=estado)

    def processar(self):

        if self.processando:
            return

        mensagem = self.mensagem.get().strip()

        if not mensagem:

            messagebox.showwarning(
                "Mensagem vazia",
                "Digite uma mensagem primeiro."
            )
            return

        try:

            ordem = tuple(self.ordem.get().split())
            posicoes = self.posicao_inicial.get().strip().upper()
            aneis = self.aneis.get().strip().upper()

            plugboard = tuple(
                self.plugboard.get().strip().upper().split()
            )

            if (
                len(posicoes) != 3
                or not posicoes.isascii()
                or not posicoes.isalpha()
            ):
                raise ValueError(
                    "Informe três letras válidas nas posições iniciais."
                )

            if (
                len(aneis) != 3
                or not aneis.isascii()
                or not aneis.isalpha()
            ):
                raise ValueError(
                    "Informe três letras válidas nos anéis."
                )

            self.maquina = EnigmaRotors(
                rotor_order=ordem,
                positions=posicoes,
                ring_settings=aneis,
                plugboard_pairs=plugboard
            )

        except (ValueError, TypeError) as erro:

            messagebox.showerror(
                "Erro de configuração",
                str(erro)
            )
            return

        self.caracteres = list(mensagem.upper())
        self.indice = 0
        self.resultado_atual = ""
        self.processando = True

        self.saida.delete(0, tk.END)

        self.apagar_lampadas()
        self.atualizar_rotores()

        self.definir_estado_botoes("disabled")

        self.canvas.itemconfig(
            self.status,
            text="MÁQUINA EM FUNCIONAMENTO..."
        )

        self.processar_proximo_caractere()

    def processar_proximo_caractere(self):

        if self.indice >= len(self.caracteres):

            self.finalizar_processamento()
            return

        caractere = self.caracteres[self.indice]

        if caractere in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":

            resultado = self.maquina.encrypt_letter(caractere)

            self.acender_lampada(resultado)
            self.atualizar_rotores()

        else:

            resultado = caractere
            self.apagar_lampadas()

        self.resultado_atual += resultado

        self.saida.delete(0, tk.END)
        self.saida.insert(0, self.resultado_atual)

        self.indice += 1

        self.root.after(
            180,
            self.processar_proximo_caractere
        )

    def finalizar_processamento(self):

        self.processando = False

        self.definir_estado_botoes("normal")

        posicoes = self.maquina.get_positions()

        self.canvas.itemconfig(
            self.status,
            text=f"PROCESSAMENTO CONCLUÍDO | ROTORES: {posicoes}"
        )

    def limpar(self):

        if self.processando:
            return

        self.mensagem.delete(0, tk.END)
        self.saida.delete(0, tk.END)

        self.apagar_lampadas()

        for nome in self.visores:

            self.canvas.itemconfig(
                self.visores[nome],
                text="A"
            )

        self.canvas.itemconfig(
            self.status,
            text="MÁQUINA AGUARDANDO OPERAÇÃO"
        )


def executar():

    root = tk.Tk()
    EnigmaVisual(root)
    root.mainloop()


if __name__ == "__main__":
    executar()
