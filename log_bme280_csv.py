import csv
import os
import time
from datetime import datetime

import qwiic_bme280


CSV_FILE = "bme280_readings.csv"
INTERVAL_SECONDS = 60


def ensure_csv_header(filename):
    if os.path.exists(filename) and os.path.getsize(filename) > 0:
        return

    with open(filename, "w", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(
            [
                "timestamp",
                "temperature_celsius",
                "humidity_percent",
                "pressure_pa",
            ]
        )


def log_reading(sensor, filename):
    timestamp = datetime.now().isoformat(timespec="seconds")
    temperature = sensor.temperature_celsius
    humidity = sensor.humidity
    pressure = sensor.pressure

    with open(filename, "a", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(
            [
                timestamp,
                f"{temperature:.2f}",
                f"{humidity:.2f}",
                f"{pressure:.2f}",
            ]
        )

    print(
        f"{timestamp} | "
        f"Temperature: {temperature:.2f} C | "
        f"Humidity: {humidity:.2f} % | "
        f"Pressure: {pressure:.2f} Pa"
    )


def main():
    sensor = qwiic_bme280.QwiicBme280()

    if not sensor.begin():
        print("Sensor not detected")
        return

    ensure_csv_header(CSV_FILE)

    try:
        while True:
            log_reading(sensor, CSV_FILE)
            time.sleep(INTERVAL_SECONDS)
    except KeyboardInterrupt:
        print("\nLogging stopped")


if __name__ == "__main__":
    main()
