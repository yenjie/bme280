import qwiic_bme280


sensor = qwiic_bme280.QwiicBme280()

if not sensor.begin():
    print("Sensor not detected")
    exit()

print(f"Temperature: {sensor.temperature_celsius:.2f} C")
print(f"Humidity: {sensor.humidity:.2f} %")
print(f"Pressure: {sensor.pressure:.2f} Pa")
