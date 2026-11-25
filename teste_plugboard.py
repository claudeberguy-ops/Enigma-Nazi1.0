
from rotors import EnigmaRotors

print("TESTE 1 - Conexoes do plugboard")

maquina = EnigmaRotors(
    rotor_order=("I", "II", "III"),
    positions="AAA",
    ring_settings="AAA",
    plugboard_pairs=("AB", "CD", "EF"),
)

assert maquina.plugboard[0] == 1
assert maquina.plugboard[1] == 0
assert maquina.plugboard[2] == 3
assert maquina.plugboard[3] == 2

print("APROVADO: conexoes funcionando!")

print("\nTESTE 2 - Limite de 10 pares")

try:
    EnigmaRotors(
        plugboard_pairs=(
            "AB", "CD", "EF", "GH", "IJ",
            "KL", "MN", "OP", "QR", "ST", "UV"
        )
    )
    print("FALHA: aceitou mais de 10 pares!")

except ValueError:
    print("APROVADO: limite de 10 pares respeitado!")

print("\nTESTE 3 - Letras repetidas")

try:
    EnigmaRotors(
        plugboard_pairs=("AB", "AC")
    )
    print("FALHA: aceitou conexoes repetidas!")

except ValueError:
    print("APROVADO: conexoes repetidas rejeitadas!")
