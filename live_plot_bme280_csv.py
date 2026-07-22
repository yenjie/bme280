import csv
from datetime import datetime

import matplotlib.dates as mdates
import matplotlib.pyplot as plt


CSV_FILE = "bme280_readings.csv"
UPDATE_INTERVAL_SECONDS = 60


def read_readings(filename):
    timestamps = []
    temperatures = []
    humidities = []
    pressures = []

    try:
        with open(filename, newline="") as csv_file:
            reader = csv.DictReader(csv_file)

            for row in reader:
                timestamps.append(datetime.fromisoformat(row["timestamp"]))
                temperatures.append(float(row["temperature_celsius"]))
                humidities.append(float(row["humidity_percent"]))
                pressures.append(float(row["pressure_pa"]))
    except FileNotFoundError:
        return timestamps, temperatures, humidities, pressures

    return timestamps, temperatures, humidities, pressures


def configure_axis(axis, ylabel):
    axis.set_ylabel(ylabel)
    axis.grid(True)


def update_plot(figure, axes, lines):
    timestamps, temperatures, humidities, pressures = read_readings(CSV_FILE)

    if not timestamps:
        figure.suptitle(f"No readings found in {CSV_FILE}")
        return

    data_sets = [temperatures, humidities, pressures]

    for axis, line, values in zip(axes, lines, data_sets):
        line.set_data(timestamps, values)
        axis.relim()
        axis.autoscale_view()

    axes[2].xaxis.set_major_formatter(mdates.DateFormatter("%Y-%m-%d %H:%M"))
    figure.autofmt_xdate()
    figure.suptitle(
        f"BME280 Sensor Readings - last update: "
        f"{datetime.now().isoformat(timespec='seconds')}"
    )
    figure.canvas.draw_idle()


def main():
    plt.ion()

    figure, axes = plt.subplots(3, 1, sharex=True, figsize=(10, 8))

    lines = [
        axes[0].plot([], [], marker="o", color="tab:red")[0],
        axes[1].plot([], [], marker="o", color="tab:blue")[0],
        axes[2].plot([], [], marker="o", color="tab:green")[0],
    ]

    configure_axis(axes[0], "Temp (C)")
    configure_axis(axes[1], "Humidity (%)")
    configure_axis(axes[2], "Pressure (Pa)")
    axes[2].set_xlabel("Time")

    figure.tight_layout()
    figure.show()

    while plt.fignum_exists(figure.number):
        update_plot(figure, axes, lines)
        plt.pause(UPDATE_INTERVAL_SECONDS)


if __name__ == "__main__":
    main()
