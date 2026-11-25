from historica.interface import executar as executar_historica
from moderna.interface import executar as executar_moderna


def menu_principal():
    while True:
        print("\n" + "=" * 50)
        print("                 ENIGMA")
        print("=" * 50)
        print("1. Enigma Histórica")
        print("2. Enigma Moderna")
        print("0. Sair")
        print("=" * 50)

        opcao = input("\nEscolha a versão que deseja executar: ").strip()

        if opcao == "1":
            executar_historica()

        elif opcao == "2":
            executar_moderna()

        elif opcao == "0":
            print("\nEncerrando o programa. Até logo!")
            break

        else:
            print("\nOpção inválida. Tente novamente.")


if __name__ == "__main__":
    menu_principal()
