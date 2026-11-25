
from rotors import EnigmaRotors

print("TESTE 1 - Entalhe do rotor central")

maquina = EnigmaRotors(
    rotor_order=("I", "II", "III"),
    positions="ADA",
    ring_settings="BBB",
)

print("Inicial:", maquina.get_positions())

maquina.step()

print("Depois do avanço:", maquina.get_positions())
print("Esperado: BEB")

assert maquina.get_positions() == "BEB"


print("\nTESTE 2 - Entalhe do rotor direito")

maquina = EnigmaRotors(
    rotor_order=("I", "II", "III"),
    positions="AAU",
    ring_settings="BBB",
)

print("Inicial:", maquina.get_positions())

maquina.step()

print("Depois do avanço:", maquina.get_positions())
print("Esperado: ABV")

assert maquina.get_positions() == "ABV"


print("\nTODOS OS TESTES MECANICOS DOS ANEIS PASSARAM!")
