
import itertools
import os
import sys
import tkinter as tk
from tkinter import ttk, messagebox

# Permite executar tanto como "python historica/interface_visual.py"
# quanto como pacote ("python main.py" -> historica.interface_visual).
sys.path.insert(
    0,
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
)

from rotors import EnigmaRotors  # noqa: E402

try:
    from PIL import Image, ImageTk
except ImportError:  # pragma: no cover - foto e opcional
    Image = None
    ImageTk = None


# Todas as ordens possiveis com os cinco rotores historicos (I-V).
ORDEM_ROTORES = [
    " ".join(combinacao)
    for combinacao in itertools.permutations(
        ("I", "II", "III", "IV", "V"), 3
    )
]


class EnigmaVisual:

    def __init__(self, root):
        self.root = root
        self.root.title("Enigma I - Máquina Histórica")
        self.root.geometry("1100x1400")
        self.root.minsize(1000, 1250)
        self.root.configure(bg="#25221d")

        # Estado da maquina: criada uma unica vez por configuracao.
        self.maquina = None
        self.config_atual = None
        self.texto_digitado = ""
        self.texto_resultado = ""

        self.lampadas = {}
        self.discos_lampadas = {}
        self.visores = {}
        self.rotulos_rotores = {}
        self.lampada_acesa = None
        self.foto_enigma = None

        self.criar_interface()

    # ------------------------------------------------------------------
    # Construcao da interface
    # ------------------------------------------------------------------
    def criar_interface(self):

        # FOTO DA MAQUINA (decorativa, acima dos controles).
        self._criar_foto()

        self.canvas = tk.Canvas(
            self.root,
            width=1100,
            height=1100,
            bg="#25221d",
            highlightthickness=0
        )
        self.canvas.pack(fill="both", expand=True)

        c = self.canvas

        # FUNDO E CAIXA DE MADEIRA
        c.create_rectangle(
            120, 25, 980, 1075,
            fill="#5c361e",
            outline="#d1a15d",
            width=8
        )

        c.create_rectangle(
            132, 37, 968, 1063,
            fill="#93613a",
            outline="#422718",
            width=5
        )

        # DETALHES DA MADEIRA
        for y in range(50, 1040, 45):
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

        centros = [400, 550, 700]

        for indice, x in enumerate(centros):

            c.create_rectangle(
                x - 53, 335, x + 53, 405,
                fill="#111410",
                outline="#a18a5c",
                width=3
            )

            rotulo = c.create_text(
                x, 346,
                text="ROTOR I",
                font=("Arial", 8, "bold"),
                fill="#d6bb82"
            )

            visor = c.create_text(
                x, 378,
                text="A",
                font=("Courier New", 27, "bold"),
                fill="#f0e5c8"
            )

            self.rotulos_rotores[indice] = rotulo
            self.visores[indice] = visor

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

                disco = c.create_oval(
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
                self.discos_lampadas[letra] = disco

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
            text="TASTATUR — clique nas teclas para cifrar",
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

                # Área de clique da tecla (cifra na hora).
                tecla_area = c.create_oval(
                    x - 23, y - 23,
                    x + 23, y + 23,
                    outline="",
                    fill=""
                )

                c.tag_bind(
                    tecla_area,
                    "<Button-1>",
                    lambda evento, l=letra: self.tecla_pressionada(l)
                )

        # ÁREA DE CONTROLES INFERIOR
        c.create_rectangle(
            220, 870, 880, 1045,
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
            300, 908,
            text="Rotores",
            fill="#e5d5ad",
            font=("Arial", 9)
        )

        self.ordem = ttk.Combobox(
            self.root,
            values=ORDEM_ROTORES,
            state="readonly",
            width=12
        )
        self.ordem.set("I II III")
        self.ordem.bind(
            "<<ComboboxSelected>>",
            lambda evento: self._configuracao_mudou()
        )

        self.canvas.create_window(
            300, 930,
            window=self.ordem
        )

        c.create_text(
            430, 908,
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
        self.posicao_inicial.bind(
            "<FocusOut>",
            lambda evento: self._configuracao_mudou()
        )

        c.create_window(
            430, 930,
            window=self.posicao_inicial
        )

        c.create_text(
            535, 908,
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
        self.aneis.bind(
            "<FocusOut>",
            lambda evento: self._configuracao_mudou()
        )

        c.create_window(
            535, 930,
            window=self.aneis
        )

        c.create_text(
            640, 908,
            text="Plugboard",
            fill="#e5d5ad",
            font=("Arial", 9)
        )

        self.plugboard = tk.Entry(
            self.root,
            width=12,
            justify="center"
        )
        self.plugboard.bind(
            "<FocusOut>",
            lambda evento: self._configuracao_mudou()
        )

        c.create_window(
            640, 930,
            window=self.plugboard
        )

        # CAMPOS DE TEXTO (atualizados a cada tecla clicada)
        c.create_text(
            340, 958,
            text="MENSAGEM DIGITADA",
            fill="#e5d5ad",
            font=("Arial", 9, "bold")
        )

        self.mensagem = tk.Entry(
            self.root,
            width=30,
            font=("Courier New", 10),
            state="readonly"
        )

        self.canvas.create_window(
            340, 980,
            window=self.mensagem
        )

        c.create_text(
            740, 958,
            text="RESULTADO — CIFRADO / DECIFRADO",
            fill="#e5d5ad",
            font=("Arial", 9, "bold")
        )

        self.saida = tk.Entry(
            self.root,
            width=30,
            font=("Courier New", 10, "bold"),
            bg="#e4dcc8",
            fg="#172b19",
            state="readonly"
        )

        self.canvas.create_window(
            740, 980,
            window=self.saida
        )

        # BOTÃO LIMPAR
        self.botao_limpar = tk.Button(
            self.root,
            text="LIMPAR",
            bg="#d1c4a5",
            command=self.limpar
        )

        self.canvas.create_window(
            550, 1018,
            window=self.botao_limpar
        )

        self.status = c.create_text(
            550, 1055,
            text="MÁQUINA AGUARDANDO OPERAÇÃO — clique numa tecla",
            font=("Courier New", 9, "bold"),
            fill="#e5d5ad"
        )

        # Teclado fisico do computador tambem cifra (quando o foco
        # nao esta num campo de configuracao).
        self.root.bind("<Key>", self._tecla_do_teclado)

        self._atualizar_rotulos_rotores()

    def _criar_foto(self):
        """Foto da maquina Enigma no topo da janela (decorativa)."""
        if Image is None:
            return

        pasta_assets = os.path.join(
            os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
            "assets",
        )

        imagem = None
        caminho_jpg = os.path.join(pasta_assets, "enigma.jpg")
        caminho_b64 = os.path.join(pasta_assets, "enigma.jpg.b64")

        try:
            if os.path.exists(caminho_jpg):
                imagem = Image.open(caminho_jpg)
            elif os.path.exists(caminho_b64):
                # Foto guardada como texto base64 (o envio ao GitHub
                # aceita apenas arquivos de texto).
                import base64
                import io

                with open(caminho_b64, "r", encoding="ascii") as arquivo:
                    dados = base64.b64decode(arquivo.read())
                imagem = Image.open(io.BytesIO(dados))
            else:
                return

            imagem.thumbnail((1100, 260))
            self.foto_enigma = ImageTk.PhotoImage(imagem)
        except Exception:
            return

        moldura = tk.Frame(self.root, bg="#25221d")
        moldura.pack(fill="x")

        rotulo = tk.Label(
            moldura,
            image=self.foto_enigma,
            bg="#25221d",
        )
        rotulo.pack()

        legenda = tk.Label(
            moldura,
            text="MÁQUINA ENIGMA I — foto ilustrativa",
            font=("Arial", 9, "italic"),
            bg="#25221d",
            fg="#c5b58c",
        )
        legenda.pack(pady=(2, 4))

    # ------------------------------------------------------------------
    # Configuracao e maquina
    # ------------------------------------------------------------------
    def _ler_configuracao(self):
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

        return ordem, posicoes, aneis, plugboard

    def _garantir_maquina(self):
        """Cria a maquina a partir da configuracao atual, se preciso.

        Se a configuracao mudou desde a ultima tecla, a maquina e
        recriada do zero e os campos de texto sao limpos.
        """
        try:
            configuracao = self._ler_configuracao()
        except (ValueError, TypeError) as erro:
            messagebox.showerror(
                "Erro de configuração",
                str(erro)
            )
            return None

        if configuracao != self.config_atual:
            try:
                ordem, posicoes, aneis, plugboard = configuracao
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
                return None

            self.config_atual = configuracao
            self._limpar_campos()
            self._atualizar_rotulos_rotores()
            self.atualizar_rotores()

        return self.maquina

    def _configuracao_mudou(self):
        """Mudanca de configuracao: reinicia a maquina e limpa tudo."""
        self.maquina = None
        self.config_atual = None
        self._limpar_campos()
        self.apagar_lampadas()
        self._atualizar_rotulos_rotores()
        self.canvas.itemconfig(
            self.status,
            text="CONFIGURAÇÃO ALTERADA — máquina reiniciada",
        )

    def _atualizar_rotulos_rotores(self):
        ordem = self.ordem.get().split()
        for indice in range(3):
            nome = ordem[indice] if indice < len(ordem) else "?"
            self.canvas.itemconfig(
                self.rotulos_rotores[indice],
                text=f"ROTOR {nome}",
            )

    # ------------------------------------------------------------------
    # Cifra por tecla (como na maquina de verdade)
    # ------------------------------------------------------------------
    def _tecla_do_teclado(self, evento):
        foco = self.root.focus_get()
        if foco is not None and foco.winfo_class() in (
            "Entry",
            "TCombobox",
            "Button",
        ):
            return
        if evento.char and evento.char.upper() in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
            self.tecla_pressionada(evento.char.upper())

    def tecla_pressionada(self, letra):
        """Cada clique cifra IMEDIATAMENTE aquela letra."""
        maquina = self._garantir_maquina()
        if maquina is None:
            return

        resultado = maquina.encrypt_letter(letra)

        self.texto_digitado += letra
        self.texto_resultado += resultado
        self._mostrar_campos()

        self.acender_lampada(resultado)
        self.atualizar_rotores()

        self.canvas.itemconfig(
            self.status,
            text=(
                f"ÚLTIMA TECLA: {letra} → {resultado} | "
                f"ROTORES: {maquina.get_positions()}"
            ),
        )

    def _mostrar_campos(self):
        for campo, texto in (
            (self.mensagem, self.texto_digitado),
            (self.saida, self.texto_resultado),
        ):
            campo.config(state="normal")
            campo.delete(0, tk.END)
            campo.insert(0, texto)
            campo.config(state="readonly")

    def _limpar_campos(self):
        self.texto_digitado = ""
        self.texto_resultado = ""
        self._mostrar_campos()

    # ------------------------------------------------------------------
    # Lampadas e rotores
    # ------------------------------------------------------------------
    def apagar_lampadas(self):
        for letra, disco in self.discos_lampadas.items():
            self.canvas.itemconfig(disco, fill="#171717")
            self.canvas.itemconfig(disco, outline="#77715f")
            _, _, texto = self.lampadas[letra]
            self.canvas.itemconfig(texto, fill="#c5b58c")
        self.lampada_acesa = None

    def acender_lampada(self, letra):
        self.apagar_lampadas()

        if letra in self.lampadas:
            disco = self.discos_lampadas[letra]
            _, _, texto = self.lampadas[letra]

            # Disco com brilho amarelo/laranja + letra acesa.
            self.canvas.itemconfig(disco, fill="#ffd94a")
            self.canvas.itemconfig(disco, outline="#fff3b0")
            self.canvas.itemconfig(texto, fill="#3a2c00")
            self.lampada_acesa = letra

    def atualizar_rotores(self):
        if self.maquina is not None:
            posicoes = self.maquina.get_positions()
        else:
            posicoes = self.posicao_inicial.get().strip().upper()
            if len(posicoes) != 3:
                posicoes = "AAA"

        for indice, letra in enumerate(posicoes):
            self.canvas.itemconfig(
                self.visores[indice],
                text=letra
            )

    # ------------------------------------------------------------------
    # Limpeza
    # ------------------------------------------------------------------
    def limpar(self):
        self.maquina = None
        self.config_atual = None
        self._limpar_campos()
        self.apagar_lampadas()
        self._atualizar_rotulos_rotores()
        self.atualizar_rotores()

        self.canvas.itemconfig(
            self.status,
            text="MÁQUINA AGUARDANDO OPERAÇÃO — clique numa tecla"
        )


def executar():
    root = tk.Tk()
    EnigmaVisual(root)
    root.mainloop()


if __name__ == "__main__":
    executar()
