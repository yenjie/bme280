import csv
from datetime import datetime

import matplotlib.dates as mdates
import matplotlib.pyplot as plt


CSV_FILE = "bme280_readings.csv"


def read_readings(filename):
    timestamps = []
    temperatures = []
    humidities = []
    pressures = []

    with open(filename, newline="") as csv_file:
        reader = csv.DictReader(csv_file)

        for row in reader:
            timestamps.append(datetime.fromisoformat(row["timestamp"]))
            temperatures.append(float(row["temperature_celsius"]))
            humidities.append(float(row["humidity_percent"]))
            pressures.append(float(row["pressure_pa"]))

    return timestamps, temperatures, humidities, pressures


def plot_readings(timestamps, temperatures, humidities, pressures):
    fig, axes = plt.subplots(3, 1, sharex=True, figsize=(10, 8))

    axes[0].plot(timestamps, temperatures, marker="o", color="tab:red")
    axes[0].set_ylabel("Temp (C)")
    axes[0].grid(True)

    axes[1].plot(timestamps, humidities, marker="o", color="tab:blue")
    axes[1].set_ylabel("Humidity (%)")
    axes[1].grid(True)

    axes[2].plot(timestamps, pressures, marker="o", color="tab:green")
    axes[2].set_ylabel("Pressure (Pa)")
    axes[2].set_xlabel("Time")
    axes[2].grid(True)

    axes[2].xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m-%d %H:%M"))
    fig.autofmt_xdate()
    fig.suptitle("BME280 Sensor Readings")
    fig.tight_layout()
    plt.show()


def main():
    try:
        timestamps, temperatures, humidities, pressures = read_readings(CSV_FILE)
    except FileNotFoundError:
        print(f"CSV file not found: {CSV_FILE}")
        return

    if not timestamps:
        print(f"No readings found in {CSV_FILE}")
        return

    plot_readings(timestamps, temperatures, humidities, pressures)


if __name__ == "__main__":
    main()
