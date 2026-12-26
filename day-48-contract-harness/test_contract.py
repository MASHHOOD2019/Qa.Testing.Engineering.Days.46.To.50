import unittest
from contract import validate, check_cases, ContractError

ORDER = {"type": "object", "required": ["id", "status", "total"], "properties": {
    "id": {"type": "string", "pattern": r"ord_[0-9]+"},
    "status": {"type": "string", "enum": ["pending", "paid", "shipped"]},
    "total": {"type": "number", "minimum": 0},
    "items": {"type": "array", "minItems": 1, "items": {"type": "object",
        "required": ["sku", "qty"], "properties": {
            "sku": {"type": "string", "minLength": 3},
            "qty": {"type": "integer", "minimum": 1, "maximum": 999}}}}}}
GOOD = {"id": "ord_42", "status": "paid", "total": 1299.5,
        "items": [{"sku": "ABC-1", "qty": 2}]}

class ContractTests(unittest.TestCase):
    def test_valid_response_passes(self): self.assertTrue(validate(GOOD, ORDER))
    def test_missing_required_names_path(self):
        bad = {k: v for k, v in GOOD.items() if k != "status"}
        with self.assertRaisesRegex(ContractError, r"\$\.status"):
            validate(bad, ORDER)
    def test_enum_violation(self):
        with self.assertRaisesRegex(ContractError, "one of"):
            validate({**GOOD, "status": "refunded"}, ORDER)
    def test_unknown_field_rejected_strict(self):
        with self.assertRaisesRegex(ContractError, "unknown"):
            validate({**GOOD, "debug": True}, ORDER)
    def test_unknown_field_allowed_when_not_strict(self):
        self.assertTrue(validate({**GOOD, "debug": True}, ORDER, strict=False))
    def test_bool_is_not_an_integer(self):
        bad = {**GOOD, "items": [{"sku": "ABC-1", "qty": True}]}
        with self.assertRaisesRegex(ContractError, r"items\[0\]\.qty"):
            validate(bad, ORDER)
    def test_nested_range_and_pattern(self):
        with self.assertRaises(ContractError):
            validate({**GOOD, "items": [{"sku": "AB", "qty": 0}]}, ORDER)
        with self.assertRaises(ContractError):
            validate({**GOOD, "id": "order-42"}, ORDER)
    def test_negative_total_and_empty_items(self):
        with self.assertRaises(ContractError): validate({**GOOD, "total": -1}, ORDER)
        with self.assertRaises(ContractError): validate({**GOOD, "items": []}, ORDER)
    def test_batch_report_counts_and_names_failures(self):
        passed, failures = check_cases([
            ("good", GOOD, ORDER),
            ("bad-status", {**GOOD, "status": "x"}, ORDER),
            ("bad-total", {**GOOD, "total": "free"}, ORDER)])
        self.assertEqual(passed, 1); self.assertEqual(len(failures), 2)
        self.assertTrue(failures[0].startswith("bad-status: $.status"))

if __name__ == "__main__":
    unittest.main(verbosity=2)
