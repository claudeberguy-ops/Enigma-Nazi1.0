
import os
import sys

# Permite executar tanto como pacote ("python main.py") quanto direto.
sys.path.insert(
    0,
    os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
)

from getpass import getpass

from crypto import encrypt_message, decrypt_message


def executar():
    while True:
        print("\n" + "=" * 45)
        print("          ENIGMA MODERNA")
        print("=" * 45)
        print("1. Criptografar mensagem")
        print("2. Descriptografar mensagem")
        print("3. Sobre o projeto")
        print("0. Voltar ao menu principal")

        opcao = input("\nEscolha uma opção: ").strip()

        if opcao == "1":
            mensagem = input("\nDigite a mensagem: ")
            senha = getpass("Digite uma senha: ")

            try:
                resultado = encrypt_message(mensagem, senha)
                print("\nMensagem criptografada:")
                print(resultado)
            except Exception as erro:
                print(f"\nErro ao criptografar: {erro}")

        elif opcao == "2":
            mensagem = input("\nCole a mensagem criptografada: ")
            senha = getpass("Digite a senha: ")

            try:
                resultado = decrypt_message(mensagem, senha)
                print("\nMensagem original:")
                print(resultado)
            except Exception as erro:
                print(f"\nErro ao descriptografar: {erro}")

        elif opcao == "3":
            print("\nENIGMA MODERNA")
            print("Criptografia baseada em AES-256-GCM.")
            print("Derivação de chaves com Argon2id.")
            print("Desenvolvida em Python.")

        elif opcao == "0":
            print("\nVoltando ao menu principal...")
            break

        else:
            print("\nOpção inválida. Tente novamente.")
