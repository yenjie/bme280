# BME280 Sensor Logger

Python scripts for reading a SparkFun Qwiic BME280 sensor, logging the results
to a CSV file, and plotting the recorded temperature, humidity, and pressure.

## Files

- `test_bme280.py`: read the sensor once and print the values.
- `log_bme280_csv.py`: append one sensor reading per minute to `bme280_readings.csv`.
- `plot_bme280_csv.py`: plot the saved CSV data in three stacked panels.
- `live_plot_bme280_csv.py`: keep a plot window open and refresh from the CSV every 60 seconds.
- `bme280_instructions.tex`: LaTeX version of the install and usage instructions.

## Installation

From this repository:

```bash
cd ~/sensors/bme280
python3 -m venv venv
source venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

On Raspberry Pi, make sure I2C is enabled before reading from the sensor.

## Quick Test

```bash
python test_bme280.py
```

## Log Data

```bash
python log_bme280_csv.py
```

The logger appends one row per minute to `bme280_readings.csv`:

```csv
timestamp,temperature_celsius,humidity_percent,pressure_pa
```

Stop logging with `Ctrl+C`.

## Plot Data

For a static plot window:

```bash
python plot_bme280_csv.py
```

For a live-updating plot window:

```bash
python live_plot_bme280_csv.py
```

The live plot reloads `bme280_readings.csv` every 60 seconds.
