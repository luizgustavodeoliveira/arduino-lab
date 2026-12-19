import time

import serial

PORTA = "/dev/ttyUSB0"
VELOCIDADE = 9600


def ler_linha(placa):
    """Lê uma linha enviada pelo Arduino e a devolve como texto, sem quebra de linha."""
    return placa.readline().decode("utf-8", errors="replace").strip()


def enviar(placa, comando):
    """Envia o comando no formato que o Arduino espera (texto + '\\n', em bytes)
    e devolve a resposta da placa."""
    placa.write((comando + "\n").encode("utf-8"))
    return ler_linha(placa)


# Abre a porta com o nome "placa" e a fecha automaticamente ao sair do bloco
with serial.Serial(PORTA, VELOCIDADE, timeout=2) as placa:
    # Limpa o buffer e espera o Arduino reiniciar e enviar a primeira mensagem
    placa.reset_input_buffer()
    time.sleep(2)
    print("Placa disse:", ler_linha(placa))

    # Percorre os comandos e envia cada um para a placa
    for comando in ["ESTADO", "LIGA", "DESLIGA"]:
        print(">", comando)
        print("<", enviar(placa, comando))
        time.sleep(1)
