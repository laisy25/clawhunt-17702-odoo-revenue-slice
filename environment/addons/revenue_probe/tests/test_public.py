from odoo.tests.common import TransactionCase


class TestRevenueProbePublic(TransactionCase):
    def test_create_record(self):
        record = self.env["revenue.probe"].create(
            {"name": "C-1", "total_cents": 10000}
        )
        self.assertEqual(record.name, "C-1")
        self.assertEqual(record.total_cents, 10000)
