
from rotors import EnigmaRotors

maquina = EnigmaRotors(
    rotor_order=("I", "II", "III"),
    positions="ADV",
    ring_settings="AAA",
)

print("Posicao inicial:", maquina.get_positions())

maquina.encrypt_letter("A")
print("Apos primeira tecla:", maquina.get_positions())

maquina.encrypt_letter("A")
print("Apos segunda tecla:", maquina.get_positions())

if maquina.get_positions() == "BFX":
    print("APROVADO: double-stepping funcionando!")
else:
    print("FALHA: verificar mecanismo dos rotores.")
