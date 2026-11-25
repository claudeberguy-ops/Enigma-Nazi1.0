
from rotors import EnigmaRotors

print("TESTE 1 - Anéis AAA")

maquina_aaa = EnigmaRotors(
    rotor_order=("I", "II", "III"),
    positions="AAA",
    ring_settings="AAA",
)

resultado_aaa = maquina_aaa.encrypt_text("AAAAA")

print("Resultado:", resultado_aaa)
print("Esperado: BDZGO")

assert resultado_aaa == "BDZGO"


print("\nTESTE 2 - Anéis BBB")

maquina_bbb = EnigmaRotors(
    rotor_order=("I", "II", "III"),
    positions="AAA",
    ring_settings="BBB",
)

resultado_bbb = maquina_bbb.encrypt_text("AAAAA")

print("Resultado:", resultado_bbb)
print("Esperado: EWTYX")

assert resultado_bbb == "EWTYX"


print("\nTESTE 3 - Descriptografia")

maquina_decodificar = EnigmaRotors(
    rotor_order=("I", "II", "III"),
    positions="AAA",
    ring_settings="BBB",
)

texto_original = maquina_decodificar.encrypt_text(
    resultado_bbb
)

print("Mensagem recuperada:", texto_original)

assert texto_original == "AAAAA"

print("\nTODOS OS TESTES DOS ANEIS FORAM APROVADOS!")
