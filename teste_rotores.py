
from rotors import EnigmaRotors

maquina = EnigmaRotors(
    rotor_order=("I", "II", "III"),
    positions="AAA",
    ring_settings="AAA",
    plugboard_pairs=(),
)

resultado = maquina.encrypt_text("AAAAA")

print("Resultado:", resultado)
print("Esperado: BDZGO")
print("Posicao final:", maquina.get_positions())

if resultado == "BDZGO":
    print("APROVADO: teste historico passou!")
else:
    print("FALHA: resultado diferente do esperado.")
