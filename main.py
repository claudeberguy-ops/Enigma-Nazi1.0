
from getpass import getpass

from crypto import encrypt_message, decrypt_message


def encrypt_option():
    print("\n--- CRIPTOGRAFAR MENSAGEM ---")

    message = input("Digite sua mensagem: ")

    if not message.strip():
        print("A mensagem nao pode estar vazia.")
        return

    password = getpass("Crie sua senha: ")
    confirmation = getpass("Confirme sua senha: ")

    if password != confirmation:
        print("As senhas nao coincidem.")
        return

    try:
        encrypted = encrypt_message(message, password)

        print("\nMENSAGEM CRIPTOGRAFADA:")
        print(encrypted)

        print("\nGuarde essa mensagem para descriptografar depois.")

    except ValueError as error:
        print("Erro:", error)


def decrypt_option():
    print("\n--- DESCRIPTOGRAFAR MENSAGEM ---")

    encrypted = input("Cole a mensagem criptografada: ")
    password = getpass("Digite sua senha: ")

    try:
        decrypted = decrypt_message(encrypted, password)

        print("\nMENSAGEM ORIGINAL:")
        print(decrypted)

    except ValueError as error:
        print("\nFalha na descriptografia:", error)


def about_option():
    print("""
====================================
           ENIGMA MODERNA
====================================

Sistema de criptografia com:

- AES-256-GCM
- Argon2id
- Nonce aleatorio
- Salt aleatorio
- Verificacao de integridade
- Simulacao historica de rotores

Versao: 1.0
====================================
""")


def main():
    while True:
        print("""
====================================
           ENIGMA MODERNA
====================================

[1] Criptografar mensagem
[2] Descriptografar mensagem
[3] Sobre a maquina
[0] Sair

====================================
""")

        option = input("Selecione uma opcao: ").strip()

        if option == "1":
            encrypt_option()

        elif option == "2":
            decrypt_option()

        elif option == "3":
            about_option()

        elif option == "0":
            print("Encerrando a Enigma Moderna...")
            break

        else:
            print("Opcao invalida.")

        input("\nPressione ENTER para continuar...")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print("\nEnigma Moderna encerrada.")
