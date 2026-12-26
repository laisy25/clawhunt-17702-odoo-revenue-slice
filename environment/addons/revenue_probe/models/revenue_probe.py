from odoo import fields, models


class RevenueProbe(models.Model):
    _name = "revenue.probe"
    _description = "Revenue allocation probe"

    name = fields.Char(required=True)
    total_cents = fields.Integer(required=True, default=0)

    def allocate(self, periods):
        """Allocate total_cents over periods; remainder goes to the last."""
        raise NotImplementedError("revenue allocation is not implemented")
