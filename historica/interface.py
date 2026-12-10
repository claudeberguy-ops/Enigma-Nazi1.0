
import os
import sys

# Permite executar tanto como pacote ("python main.py") quanto direto.
sys.path.insert(
    0,
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
)

from rotors import EnigmaRotors


def configurar_maquina():
    print("\n--- CONFIGURAÇÃO DA ENIGMA HISTÓRICA ---")

    ordem = input(
        "Ordem dos rotores (exemplo: I II III): "
    ).upper().split()

    if len(ordem) != 3 or len(set(ordem)) != 3:
        raise ValueError("Informe três rotores diferentes.")

    posicoes = input(
        "Posições iniciais (exemplo: AAA): "
    ).upper()

    aneis = input(
        "Configuração dos anéis (exemplo: AAA): "
    ).upper()

    plugboard_texto = input(
        "Plugboard (exemplo: AB CD EF; deixe vazio para nenhum): "
    ).upper().strip()

    plugboard = tuple(plugboard_texto.split()) if plugboard_texto else ()

    if len(posicoes) != 3 or len(aneis) != 3:
        raise ValueError(
            "Posições e anéis devem ter exatamente três letras."
        )

    return EnigmaRotors(
        rotor_order=tuple(ordem),
        positions=posicoes,
        ring_settings=aneis,
        plugboard_pairs=plugboard
    )


def escolher_modo():
    print("\n" + "=" * 45)
    print("          ENIGMA HISTÓRICA")
    print("=" * 45)
    print("1. Modo normal (texto)")
    print("2. Modo visual (máquina Enigma)")
    print("0. Voltar ao menu principal")

    return input("\nEscolha o modo: ").strip()


def executar():
    while True:
        modo = escolher_modo()

        if modo == "0":
            print("\nVoltando ao menu principal...")
            break

        elif modo == "1":
            executar_modo_normal()

        elif modo == "2":
            # Importacao tardia: o modo visual precisa de Tkinter
            # (ambiente grafico) e nao deve impedir o modo texto.
            from historica.interface_visual import executar as executar_visual

            print("\nAbrindo a máquina Enigma visual...")
            print("Feche a janela para voltar ao menu.")
            executar_visual()

        else:
            print("\nOpção inválida. Tente novamente.")


def executar_modo_normal():
    while True:
        print("\n" + "=" * 45)
        print("          ENIGMA HISTÓRICA")
        print("=" * 45)
        print("1. Criptografar mensagem")
        print("2. Descriptografar mensagem")
        print("0. Voltar ao menu principal")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "0":
            print("\nVoltando ao menu histórico...")
            break

        elif opcao in ("1", "2"):
            try:
                maquina = configurar_maquina()

                if opcao == "1":
                    mensagem = input("\nDigite a mensagem: ")
                else:
                    mensagem = input(
                        "\nDigite a mensagem criptografada: "
                    )

                resultado = maquina.encrypt_text(mensagem)

                if opcao == "1":
                    print("\nMensagem criptografada:")
                else:
                    print("\nMensagem descriptografada:")

                print(resultado)
                print(
                    "\nPosição final dos rotores:",
                    maquina.get_positions()
                )

            except ValueError as erro:
                print("\nErro na configuração:", erro)

            except Exception as erro:
                print("\nOcorreu um erro:", erro)

        else:
            print("\nOpção inválida. Tente novamente.")
