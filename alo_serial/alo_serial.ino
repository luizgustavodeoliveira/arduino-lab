#define PINO_LED 2

bool ledLigado = false;

void setup() {
  pinMode(PINO_LED, OUTPUT);
  digitalWrite(PINO_LED, LOW);

  Serial.begin(9600);
  Serial.setTimeout(100);
  Serial.println("PRONTO");
}

void loop() {
  if (Serial.available() == 0) {
    return;
  }

  // Lê o comando até a quebra de linha e remove espaços e '\r'
  String comando = Serial.readStringUntil('\n');
  comando.trim();

  if (comando.length() == 0) {
    return;
  }

  if (comando == "LIGA") {
    digitalWrite(PINO_LED, HIGH);
    ledLigado = true;
    Serial.println("OK LIGADO");
  } else if (comando == "DESLIGA") {
    digitalWrite(PINO_LED, LOW);
    ledLigado = false;
    Serial.println("OK DESLIGADO");
  } else if (comando == "ESTADO") {
    Serial.println(ledLigado ? "ESTADO LIGADO" : "ESTADO DESLIGADO");
  } else {
    Serial.println("ERRO COMANDO");
  }
}
