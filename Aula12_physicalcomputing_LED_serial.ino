const int ledAmarelo = 8;
const int ledVerde = 9;
const int ledVermelho = 10;
 
void setup() {
  Serial.begin(9600);
  pinMode(ledAmarelo, OUTPUT);
  pinMode(ledVerde, OUTPUT);
  pinMode(ledVermelho, OUTPUT);
  digitalWrite(ledAmarelo, LOW);
  digitalWrite(ledVerde, LOW);
  digitalWrite(ledVermelho, HIGH);
}
 
void loop() {
  if (Serial.available() > 0) {
    char comando = Serial.read();
    // Desliga todos antes de acender um
    digitalWrite(ledAmarelo, LOW);
    digitalWrite(ledVerde, LOW);
    digitalWrite(ledVermelho, LOW);
 
    switch (comando) {
      case 'Y': // Amarelo
        digitalWrite(ledAmarelo, HIGH);
        break;
      case 'G': // Verde
        digitalWrite(ledVerde, HIGH);
        break;
      case 'R': // Vermelho
        digitalWrite(ledVermelho, HIGH);
        break;
    }
  }
}