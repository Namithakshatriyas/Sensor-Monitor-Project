# Interface Specification — Sensor Monitor (Simulated)

## 1. Purpose
Define the virtual input record accepted by the simulated sensor monitor and the output produced after validation.

## 2. Input interface
Transport for this exercise: local CSV file or JSON array. One object/row represents one sensor sample.

| Field | Type | Required | Contract |
|---|---|---:|---|
| sample_id | string | Yes | Non-empty identifier; preserve original text |
| timestamp | string | Yes | ISO 8601 date-time; UTC recommended |
| sensor | string enum | Yes | voltage / current / temperature |
| value | number | Yes | Numeric, non-negative |
| threshold | number | Yes | Numeric, non-negative; same unit as value |
| status | string enum | Yes | open / pending / closed |

## 3. Units
Proposed assumptions: voltage → V; current → A; temperature → °C. The supplied data dictionary visible in the task screenshots does not specify physical units, so these are explicit design assumptions requiring confirmation. No conversion is performed.

## 4. Output interface
CSV output preserves the six input fields and adds:
- `validation`: ACCEPTED or REJECTED
- `threshold_result`: ABOVE_THRESHOLD, WITHIN_THRESHOLD, or NOT_EVALUATED
- `errors`: empty for accepted records; reason(s) for rejected records

## 5. Validation behavior
- Reject missing required fields.
- Reject invalid ISO 8601 timestamps.
- Reject unsupported sensor names or statuses.
- Reject non-numeric or negative value/threshold.
- Compare valid numeric value with threshold; equality is WITHIN_THRESHOLD.

## 6. Assumptions and limitations
- Data is fictional and used only for practice.
- No physical sensor or production connection exists.
- Threshold is interpreted as an upper limit.
- Units are proposed assumptions, not confirmed metadata.
- No automatic repair or replacement of missing values.
