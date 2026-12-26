from odoo.tests.common import TransactionCase


class TestRevenueAllocation(TransactionCase):
    def new_record(self, total_cents):
        return self.env["revenue.probe"].create(
            {"name": "probe", "total_cents": total_cents}
        )

    def test_remainder_goes_to_last_period(self):
        record = self.new_record(10000)
        self.assertEqual(
            record.allocate(["2026-01", "2026-02", "2026-03"]),
            [3333, 3333, 3334],
        )

    def test_even_split(self):
        record = self.new_record(90000)
        self.assertEqual(
            record.allocate(["2026-01", "2026-02", "2026-03", "2026-04"]),
            [22500, 22500, 22500, 22500],
        )

    def test_small_amount(self):
        record = self.new_record(1)
        self.assertEqual(record.allocate(["2026-01", "2026-02", "2026-03"]), [0, 0, 1])

    def test_zero_amount(self):
        record = self.new_record(0)
        self.assertEqual(record.allocate(["2026-01", "2026-02"]), [0, 0])

    def test_single_period(self):
        record = self.new_record(12345)
        self.assertEqual(record.allocate(["2026-01"]), [12345])

    def test_empty_periods_rejected(self):
        record = self.new_record(100)
        with self.assertRaises(ValueError):
            record.allocate([])

    def test_negative_amount_rejected(self):
        record = self.new_record(-1)
        with self.assertRaises(ValueError):
            record.allocate(["2026-01", "2026-02"])
