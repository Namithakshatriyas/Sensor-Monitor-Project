# Sensor Monitor (Simulated) — Task 1: Define Interfaces

## Project purpose
This is a fictional, software-only sensor-monitoring exercise for defining and validating a virtual sensor data interface. It does not connect to physical sensors, production systems, or real accounts.

## Interface contract
Each record contains six required fields:

| Field | Type / format | Meaning |
|---|---|---|
| `sample_id` | string | Unique sample identifier; preserve as text |
| `timestamp` | ISO 8601 string | Sample date/time, preferably UTC with `Z` |
| `sensor` | enum string | `voltage`, `current`, or `temperature` |
| `value` | non-negative number | Simulated sensor reading |
| `threshold` | non-negative number | Comparison limit for that reading |
| `status` | enum string | `open`, `pending`, or `closed` |

### Units and assumptions
The supplied data dictionary screenshot describes `value` and `threshold` as numeric/fictitious practice values but does not define physical units. For this interface proposal, the assumed units are voltage = volts (V), current = amperes (A), and temperature = degrees Celsius (°C). These are documented assumptions and must be confirmed by the task owner before being treated as authoritative. The program compares each value and threshold in the same sensor's assumed unit.

## Processing rules
1. Input can be CSV or JSON; JSON must be a list of objects.
2. All six fields are required.
3. Timestamp must parse as ISO 8601.
4. Sensor must be one of the three supported sensor names.
5. Value and threshold must be numeric and non-negative.
6. Status must be `open`, `pending`, or `closed`.
7. Valid records are accepted and classified as `ABOVE_THRESHOLD` when value > threshold, otherwise `WITHIN_THRESHOLD`.
8. Invalid records are rejected with a readable error message. No missing values are silently filled.

## Setup and run
Requires Python 3.9+; no third-party packages are needed.

```bash
python sensor_monitor.py input/sample-practice-data-SYNTHETIC.csv
```

To process the supplied task file, copy the original `practice-data.csv` into `input/` and run:

```bash
python sensor_monitor.py input/practice-data.csv -o output/sensor-output.csv
```

For JSON:

```bash
python sensor_monitor.py input/mock-input-example.json -o output/mock-output.csv
```

## Files
- `input/`: example input files. The included CSV is explicitly synthetic starter data, not the task's original 24-row practice file.
- `sensor_monitor.py`: validator and processor.
- `output/`: generated output location.
- `documentation/interface-spec.md`: concise interface specification.
- `documentation/validation-report.md`: validation cases and evidence status.
- `tests/test_sensor_monitor.py`: automated unit tests.

## Limitations
This is a simulated interface only. It does not read hardware, calibrate sensors, authenticate devices, or send alerts. Threshold meaning and physical units require confirmation. The sample dataset in this package is synthetic; replace it with the exact supplied practice-data.csv before final submission and retain that original file unchanged.
