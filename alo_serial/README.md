# Alô Serial

Controle de um LED no Arduino a partir do computador, usando comunicação serial (USB) e Python.

O Arduino fica escutando a porta serial e liga ou desliga o LED conforme o comando recebido. Do lado do computador, um script Python envia os comandos e mostra as respostas da placa.

## Estrutura

| Arquivo | Descrição |
|---|---|
| `alo_serial.ino` | Código do Arduino: recebe os comandos pela serial e controla o LED. |
| `teste_comandos.py` | Envia `ESTADO`, `LIGA` e `DESLIGA` em sequência e mostra as respostas. |
| `controle.py` | Modo interativo: você digita os comandos no terminal. |
| `requirements.txt` | Dependências Python (`pyserial`). |

## Materiais

- Placa Arduino (ou compatível) com cabo USB
- 1 LED
- 1 resistor de 220 Ω a 330 Ω
- Protoboard e jumpers

## Montagem

```
Pino 2 ──── resistor ──── (+) LED (−) ──── GND
```

A perna maior do LED (anodo, +) vai para o lado do resistor, e a perna menor (catodo, −) vai para o GND.

> O pino está definido como `PINO_LED` no início de `alo_serial.ino`. Para usar outro pino, basta alterar esse valor.

## Protocolo

A comunicação é feita a **9600 baud**. Cada comando é um texto terminado em quebra de linha (`\n`), e a placa responde com uma linha.

| Comando | Resposta | Efeito |
|---|---|---|
| `LIGA` | `OK LIGADO` | Liga o LED |
| `DESLIGA` | `OK DESLIGADO` | Desliga o LED |
| `ESTADO` | `ESTADO LIGADO` ou `ESTADO DESLIGADO` | Informa o estado atual do LED |
| qualquer outro | `ERRO COMANDO` | Nenhum |

Ao ligar ou reiniciar, a placa envia `PRONTO`.

## Como usar

### 1. Enviar o código para o Arduino

Abra `alo_serial.ino` na Arduino IDE, selecione a placa e a porta em **Ferramentas** e clique em **Carregar**.

Depois de carregar, **feche o Monitor Serial** da IDE, porque só um programa pode usar a porta por vez.

### 2. Preparar o Python

Dentro da pasta `alo_serial`:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

### 3. Configurar a porta

Os scripts usam `/dev/ttyUSB0` por padrão. Se a sua placa aparecer em outra porta, altere a constante `PORTA` no início de `teste_comandos.py` e de `controle.py`.

| Sistema | Porta típica |
|---|---|
| Linux | `/dev/ttyUSB0` ou `/dev/ttyACM0` |
| macOS | `/dev/cu.usbserial-XXXX` ou `/dev/cu.usbmodemXXXX` |
| Windows | `COM3`, `COM4`, ... |

Para listar as portas disponíveis:

```bash
python -m serial.tools.list_ports
```

### 4. Rodar

Teste automático:

```bash
python teste_comandos.py
```

Saída esperada:

```
Placa disse: PRONTO
> ESTADO
< ESTADO DESLIGADO
> LIGA
< OK LIGADO
> DESLIGA
< OK DESLIGADO
```

Modo interativo:

```bash
python controle.py
```

Digite `LIGA`, `DESLIGA` ou `ESTADO` (maiúsculas ou minúsculas). Para sair, digite `SAIR` ou pressione `Ctrl+C`.

## Problemas comuns

- **`Permission denied: '/dev/ttyUSB0'` (Linux):** adicione seu usuário ao grupo `dialout` e faça logout e login de novo:
  ```bash
  sudo usermod -aG dialout $USER
  ```
- **`could not open port` ou porta ocupada:** feche o Monitor Serial da Arduino IDE ou qualquer outro programa usando a porta.
- **`Placa disse:` aparece vazio:** a placa demorou mais que o esperado para reiniciar. Os comandos seguintes funcionam normalmente; se quiser, aumente o `time.sleep(2)` nos scripts.
- **Resposta `ERRO COMANDO`:** confira se o comando foi digitado corretamente.
