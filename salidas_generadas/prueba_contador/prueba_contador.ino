// Codigo generado por arduino_dsl_compiler


void setup() {
  Serial.begin(9600);
}

void loop() {
  int contador = 1;
  while (contador<100) {
  Serial.println(contador);
  delay(100);
  contador = contador+1;
  }
  Serial.println(-1);
}
