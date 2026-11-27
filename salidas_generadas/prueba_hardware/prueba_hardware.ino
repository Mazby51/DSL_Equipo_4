// Codigo generado por arduino_dsl_compiler

const int boton = 2;
const int led = 13;
const int buzzer = 8;
const int sensor = A0;

void setup() {
  Serial.begin(9600);
  pinMode(boton, INPUT);
  pinMode(led, OUTPUT);
  pinMode(buzzer, OUTPUT);
  pinMode(sensor, INPUT);
}

void loop() {
  int estado = digitalRead(boton);
  int valor = analogRead(sensor);
  if (estado==1) {
  digitalWrite(led, HIGH);
  digitalWrite(buzzer, HIGH);
  delay(500);
  digitalWrite(buzzer, LOW);
  } else {
  digitalWrite(led, LOW);
  }
  if (valor>512) {
  digitalWrite(led, HIGH);
  delay(500);
  digitalWrite(led, LOW);
  delay(500);
  }
}
