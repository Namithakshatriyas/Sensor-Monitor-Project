import unittest
from sensor_monitor import validate_record, process

BASE = {
    "sample_id": "TEST-001",
    "timestamp": "2026-01-01T08:00:00Z",
    "sensor": "voltage",
    "value": 42,
    "threshold": 60,
    "status": "open",
}

class SensorMonitorTests(unittest.TestCase):
    def test_valid_record_accepted(self):
        ok, errors = validate_record(BASE)
        self.assertTrue(ok, errors)

    def test_missing_field_rejected(self):
        record = dict(BASE)
        del record["status"]
        ok, errors = validate_record(record)
        self.assertFalse(ok)
        self.assertTrue(any("missing required field" in e for e in errors))

    def test_negative_value_rejected(self):
        record = dict(BASE, value=-1)
        ok, errors = validate_record(record)
        self.assertFalse(ok)
        self.assertTrue(any("non-negative" in e for e in errors))

    def test_above_threshold_classification(self):
        result = process([dict(BASE, value=61)])[0]
        self.assertEqual(result["threshold_result"], "ABOVE_THRESHOLD")

if __name__ == "__main__":
    unittest.main()
