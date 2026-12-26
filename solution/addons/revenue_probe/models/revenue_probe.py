from odoo import fields, models


class RevenueProbe(models.Model):
    _name = "revenue.probe"
    _description = "Revenue allocation probe"

    name = fields.Char(required=True)
    total_cents = fields.Integer(required=True, default=0)

    def allocate(self, periods):
        """Allocate total_cents over periods; remainder goes to the last."""
        if not periods:
            raise ValueError("at least one period is required")
        if self.total_cents < 0:
            raise ValueError("total_cents must not be negative")
        base, remainder = divmod(self.total_cents, len(periods))
        return [base] * (len(periods) - 1) + [base + remainder]
