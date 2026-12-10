# ENIGMA — Simulador Histórico e Criptografia Moderna

Projeto em Python com duas versões de criptografia:

- **Enigma Histórica:** simulação da máquina Enigma I (rotores I–V,
  posições iniciais, anéis e plugboard), em dois modos:
  - **Modo normal (texto):** configuração pelo terminal.
  - **Modo visual (máquina):** foto da máquina Enigma, teclado clicável
    que cifra letra por letra na hora, rotores girando, lâmpada acendendo
    e campos com a mensagem digitada e o resultado.
- **Enigma Moderna:** criptografia com AES-256-GCM e derivação de chaves
  com Argon2id.

A documentação completa está em `REDME.txt`.

## Como executar

```bash
python -m venv .venv
# Windows: .\.venv\Scripts\activate
# Linux/macOS: source .venv/bin/activate
pip install -r requirements.txt
python main.py
```

Menu principal:

```text
1. Enigma Histórica (modo normal ou visual)
2. Enigma Moderna
0. Sair
```

O modo visual precisa de ambiente gráfico (Tkinter).

## Testes

```bash
python teste_rotores.py
python teste_aneis.py
python teste_aneis_mecanica.py
python teste_double_step.py
python teste_plugboard.py
python teste_seguranca.py
```

## Estrutura

```text
main.py                  Menu principal
rotors.py                Lógica da Enigma histórica (rotores, anéis, plugboard)
crypto.py                Lógica da Enigma moderna (AES-256-GCM + Argon2id)
historica/interface.py   Menu da versão histórica (normal / visual)
historica/interface_visual.py   Máquina Enigma visual (Tkinter)
moderna/interface.py     Menu da versão moderna
assets/enigma.jpg.b64  Foto ilustrativa da máquina Enigma I
                     (base64; o programa decodifica ao abrir)
REDME.txt                Documentação detalhada do projeto
```
