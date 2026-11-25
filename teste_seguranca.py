
from crypto import encrypt_message, decrypt_message

mensagem = "SEGREDO"
senha_correta = "SenhaCorreta123!"
senha_errada = "SenhaErrada123!"

cifrada = encrypt_message(mensagem, senha_correta)

print("Testando senha incorreta...")

try:
    recuperada = decrypt_message(cifrada, senha_errada)

    print("FALHA: senha incorreta foi aceita!")
    print("Resultado:", recuperada)

except ValueError:
    print("APROVADO: senha incorreta rejeitada!")
