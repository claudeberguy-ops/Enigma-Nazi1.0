
import string

ALPHABET = string.ascii_uppercase

# Rotores inspirados nos modelos históricos da Enigma
ROTOR_I = "EKMFLGDQVZNTOWYHXUSPAIBRCJ"
ROTOR_II = "AJDKSIRUXBLHWTMCQGZNPYFVOE"
ROTOR_III = "BDFHJLCPRTXVZNYEIWGAKMUSQO"

# Refletor B histórico
REFLECTOR_B = "YRUHQSLDPXNGOKMIEBFZCWVJAT"


class EnigmaRotors:
    def __init__(self, positions=(0, 0, 0)):
        self.rotors = [ROTOR_I, ROTOR_II, ROTOR_III]
        self.positions = list(positions)

    def step(self):
        """Avança os rotores de forma simplificada."""
        self.positions[2] = (self.positions[2] + 1) % 26

        if self.positions[2] == 0:
            self.positions[1] = (self.positions[1] + 1) % 26

            if self.positions[1] == 0:
                self.positions[0] = (self.positions[0] + 1) % 26

    def encrypt_letter(self, letter):
        if letter not in ALPHABET:
            return letter

        self.step()
        index = ALPHABET.index(letter)

        # Passagem pelos rotores
        for rotor, position in reversed(
            list(zip(self.rotors, self.positions))
        ):
            index = (index + position) % 26
            index = rotor.index(ALPHABET[index])
            index = (index - position) % 26

        # Refletor
        index = REFLECTOR_B.index(ALPHABET[index])
        return ALPHABET[index]

    def encrypt_text(self, text):
        result = []

        for character in text.upper():
            result.append(self.encrypt_letter(character))

        return "".join(result)
