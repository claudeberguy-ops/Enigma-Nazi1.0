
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


def executar():
    while True:
        print("\n" + "=" * 45)
        print("          ENIGMA HISTÓRICA")
        print("=" * 45)
        print("1. Criptografar mensagem")
        print("2. Descriptografar mensagem")
        print("0. Voltar ao menu principal")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "0":
            print("\nVoltando ao menu principal...")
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
