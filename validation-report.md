# Validation Report — Starter Evidence

## Test cases

| ID | Scenario / input | Expected result | Observed result | Status |
|---|---|---|---|---|
| TC-01 | Valid record: voltage value 42, threshold 60 | Accepted; WITHIN_THRESHOLD | To be recorded when run with the task's supplied dataset | Pending task-data run |
| TC-02 | Remove required `status` field | Rejected with missing-field error | Automated unit test confirms rejection | Pass (unit test) |
| TC-03 | Set numeric `value` to -1 | Rejected with non-negative error | Automated unit test confirms rejection | Pass (unit test) |
| TC-04 | Valid record with value 61, threshold 60 | Accepted; ABOVE_THRESHOLD | Automated unit test confirms classification | Pass (unit test) |

## Evidence
Run the unit tests:
```bash
python -m unittest discover -s tests -v
```
Run the sample:
```bash
python sensor_monitor.py input/sample-practice-data-SYNTHETIC.csv
```
The terminal output and generated `output/sensor-output.csv` are evidence. Save a screenshot after running these commands.

## Important data qualification
The supplied practice-data.csv and validation-template.csv were not available as actual files when this starter package was assembled. Therefore TC-01 and the full 24-record dataset validation remain pending. Do not claim the complete task dataset has been validated until the exact supplied files have been processed and the observed results recorded.
