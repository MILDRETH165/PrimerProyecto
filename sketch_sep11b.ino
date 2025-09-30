#include <DHT.h>

#define DHTTYPE DHT11    
#define DHTPIN 2          

DHT dht(DHTPIN, DHTTYPE);

void setup() {
  Serial.begin(9600);
  dht.begin();
}

void loop() {
  delay(2000);  // Esperar 2 segundos entre lecturas

  float humidity = dht.readHumidity();
  float temperature = dht.readTemperature();

  // Verificar si hubo error en la lectura
  if (isnan(humidity) || isnan(temperature)) {
    Serial.println("Error al leer del SENSOR");
    return;
    
  }

  // Mostrar los valores en el monitor serial
  Serial.print("Humidity: ");
  Serial.print(humidity);
  Serial.print(" %Temperature: ");
  Serial.print(temperature);
  Serial.println(" °C");
}

