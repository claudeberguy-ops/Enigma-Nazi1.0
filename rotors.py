
import string

ALPHABET = string.ascii_uppercase
ALPHABET_SIZE = 26


# Fiações históricas dos rotores da Enigma I.
ROTOR_DATA = {
    "I": {
        "wiring": "EKMFLGDQVZNTOWYHXUSPAIBRCJ",
        "notch": "Q",
    },
    "II": {
        "wiring": "AJDKSIRUXBLHWTMCQGZNPYFVOE",
        "notch": "E",
    },
    "III": {
        "wiring": "BDFHJLCPRTXVZNYEIWGAKMUSQO",
        "notch": "V",
    },
    "IV": {
        "wiring": "ESOVPZJAYQUIRHXLNFTGKDCMWB",
        "notch": "J",
    },
    "V": {
        "wiring": "VZBRGITYUPSDNHLXAWMJQOFECK",
        "notch": "Z",
    },
}


# Refletor B histórico.
REFLECTOR_B = "YRUHQSLDPXNGOKMIEBFZCWVJAT"


class EnigmaRotors:

    def __init__(
        self,
        rotor_order=("I", "II", "III"),
        positions="AAA",
        ring_settings="AAA",
        plugboard_pairs=(),
    ):

        # Validar seleção dos rotores.
        if len(rotor_order) != 3:
            raise ValueError(
                "Selecione exatamente tres rotores."
            )

        if len(set(rotor_order)) != 3:
            raise ValueError(
                "Os rotores nao podem se repetir."
            )

        for rotor in rotor_order:
            if rotor not in ROTOR_DATA:
                raise ValueError(
                    f"Rotor desconhecido: {rotor}"
                )

        self.rotor_order = tuple(rotor_order)

        # Validar posições iniciais.
        self.positions = self._validate_letters(
            positions,
            "posicoes"
        )

        # Validar configurações dos anéis.
        self.ring_settings = self._validate_letters(
            ring_settings,
            "configuracoes dos aneis"
        )

        # Preparar plugboard.
        self.plugboard = list(range(ALPHABET_SIZE))

        self._configure_plugboard(plugboard_pairs)

        # Preparar rotores e suas fiações inversas.
        self.rotors = []

        for name in self.rotor_order:

            wiring = ROTOR_DATA[name]["wiring"]

            inverse = [0] * ALPHABET_SIZE

            for index, letter in enumerate(wiring):
                inverse[ord(letter) - 65] = index

            self.rotors.append({
                "wiring": wiring,
                "inverse": inverse,
                "notch": ord(
                    ROTOR_DATA[name]["notch"]
                ) - 65,
            })

    @staticmethod
    def _validate_letters(value, description):

        if (
            not isinstance(value, str)
            or len(value) != 3
            or any(letter not in ALPHABET for letter in value)
        ):
            raise ValueError(
                f"{description.capitalize()} devem conter tres letras A-Z."
            )

        return [
            ord(letter) - 65
            for letter in value
        ]

    def _configure_plugboard(self, pairs):

        if len(pairs) > 10:
            raise ValueError(
                "O plugboard aceita no maximo 10 pares."
            )

        used = set()

        for pair in pairs:

            if (
                not isinstance(pair, str)
                or len(pair) != 2
                or any(letter not in ALPHABET for letter in pair)
            ):
                raise ValueError(
                    "Cada conexao deve conter duas letras A-Z."
                )

            a = ord(pair[0]) - 65
            b = ord(pair[1]) - 65

            if (
                a == b
                or a in used
                or b in used
            ):
                raise ValueError(
                    "Conexoes do plugboard nao podem repetir letras."
                )

            self.plugboard[a] = b
            self.plugboard[b] = a

            used.update((a, b))

    def _at_notch(self, rotor_index):

        rotor = self.rotors[rotor_index]

        physical_position = (
            self.positions[rotor_index]
            + self.ring_settings[rotor_index]
        ) % ALPHABET_SIZE

        return physical_position == rotor["notch"]

    def step(self):

        middle_notch = self._at_notch(1)
        right_notch = self._at_notch(2)

        # Dupla movimentação do rotor central.
        if middle_notch:

            self.positions[0] = (
                self.positions[0] + 1
            ) % ALPHABET_SIZE

            self.positions[1] = (
                self.positions[1] + 1
            ) % ALPHABET_SIZE

        elif right_notch:

            self.positions[1] = (
                self.positions[1] + 1
            ) % ALPHABET_SIZE

        # Rotor direito avança sempre.
        self.positions[2] = (
            self.positions[2] + 1
        ) % ALPHABET_SIZE

    def _pass_forward(self, value, rotor_index):

        rotor = self.rotors[rotor_index]

        offset = (
            self.positions[rotor_index]
            - self.ring_settings[rotor_index]
        )

        shifted = (
            value + offset
        ) % ALPHABET_SIZE

        wired = ord(
            rotor["wiring"][shifted]
        ) - 65

        return (
            wired - offset
        ) % ALPHABET_SIZE

    def _pass_backward(self, value, rotor_index):

        rotor = self.rotors[rotor_index]

        offset = (
            self.positions[rotor_index]
            - self.ring_settings[rotor_index]
        )

        shifted = (
            value + offset
        ) % ALPHABET_SIZE

        wired = rotor["inverse"][shifted]

        return (
            wired - offset
        ) % ALPHABET_SIZE

    def encrypt_letter(self, letter):

        if not isinstance(letter, str) or len(letter) != 1:
            raise ValueError(
                "Informe apenas uma letra."
            )

        letter = letter.upper()

        if letter not in ALPHABET:
            raise ValueError(
                "Apenas letras de A a Z sao aceitas."
            )

        # Avanço dos rotores antes da criptografia.
        self.step()

        value = ord(letter) - 65

        # Plugboard de entrada.
        value = self.plugboard[value]

        # Ida: direita, centro, esquerda.
        for rotor_index in (2, 1, 0):
            value = self._pass_forward(
                value,
                rotor_index
            )

        # Refletor B.
        value = ord(
            REFLECTOR_B[value]
        ) - 65

        # Volta: esquerda, centro, direita.
        for rotor_index in (0, 1, 2):
            value = self._pass_backward(
                value,
                rotor_index
            )

        # Plugboard de saída.
        value = self.plugboard[value]

        return ALPHABET[value]

    def encrypt_text(self, text):

        result = []

        for character in text:

            if (
                len(character) == 1
                and character.upper() in ALPHABET
            ):
                result.append(
                    self.encrypt_letter(character)
                )
            else:
                result.append(character)

        return "".join(result)

    def get_positions(self):

        return "".join(
            ALPHABET[position]
            for position in self.positions
        )
