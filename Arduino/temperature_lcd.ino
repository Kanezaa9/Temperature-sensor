#include <LiquidCrystal.h>

LiquidCrystal lcd(12, 11, 5, 4, 3, 2);

String candidateName = "KANEZA KESI JEAN CLAUDE";

int sensorPin = A0;
int scrollPos = 0;
unsigned long previousMillis = 0;

void setup()
{
  Serial.begin(9600);
  lcd.begin(16, 2);
}

void loop()
{
  int value = analogRead(sensorPin);

  float voltage = value * (5.0 / 1023.0);
  float temperature = voltage * 100.0;

  if (millis() - previousMillis > 300)
  {
    previousMillis = millis();

    if (candidateName.length() > 16)
    {
      String text = candidateName + "   ";

      lcd.setCursor(0, 0);

      for (int i = 0; i < 16; i++)
      {
        lcd.print(text[(scrollPos + i) % text.length()]);
      }

      scrollPos++;

      if (scrollPos >= text.length())
      {
        scrollPos = 0;
      }
    }
    else
    {
      lcd.setCursor(0, 0);
      lcd.print(candidateName);
    }
  }

  lcd.setCursor(0, 1);
  lcd.print("Temp:");
  lcd.print(temperature);
  lcd.print((char)223);
  lcd.print("C ");

  Serial.println(temperature);

  delay(1000);
}
