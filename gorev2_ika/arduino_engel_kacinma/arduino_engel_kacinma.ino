//[YZ]

const int TRIG = 7;
const int ECHO = 8;

const int IN1 = 5;    
const int IN2 = 6;
const int IN3 = 9;    
const int IN4 = 10;

const int ENGEL_MESAFESI = 20;   // cm

void setup() {
  pinMode(TRIG, OUTPUT);
  pinMode(ECHO, INPUT);
  pinMode(IN1, OUTPUT);
  pinMode(IN2, OUTPUT);
  pinMode(IN3, OUTPUT);
  pinMode(IN4, OUTPUT);
  Serial.begin(9600);
}

long mesafeOlc() {
  digitalWrite(TRIG, LOW);
  delayMicroseconds(2);
  digitalWrite(TRIG, HIGH);
  delayMicroseconds(10);
  digitalWrite(TRIG, LOW);

  long sure = pulseIn(ECHO, HIGH);
  if (sure == 0) {
    return 999;              
  }
  return sure * 0.034 / 2;
}

void ileri() {
  digitalWrite(IN1, HIGH);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, HIGH);
  digitalWrite(IN4, LOW);
}

void dur() {
  digitalWrite(IN1, LOW);
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW);
  digitalWrite(IN4, LOW);
}

void don() {
  digitalWrite(IN1, HIGH);   
  digitalWrite(IN2, LOW);
  digitalWrite(IN3, LOW);     
  digitalWrite(IN4, HIGH);
}

void loop() {
  long mesafe = mesafeOlc();
  Serial.print("Mesafe (cm): ");
  Serial.println(mesafe);

  if (mesafe > ENGEL_MESAFESI) {
    ileri();
  } else {
    dur();
    delay(500);
    don();
    delay(600);
    dur();
  }
  delay(50);
}