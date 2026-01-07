from odoo import api, fields, models


class PosOrder(models.Model):
    _inherit = "pos.order"

    invoice_serial = fields.Char(string="Invoice Serial", readonly=True, copy=False, index=True)

    @api.model
    def get_next_invoice_serial(self):
        """Return the next POS invoice serial from the sequence.

        Called by the POS frontend to reserve a serial before validating/printing.
        """
        return self.env["ir.sequence"].next_by_code("pos.invoice.serial") or ""

    @api.model_create_multi
    def create(self, vals_list):
        seq = self.env["ir.sequence"]
        for vals in vals_list:
            # Only assign if it wasn't already reserved by the POS frontend
            if not vals.get("invoice_serial"):
                vals["invoice_serial"] = seq.next_by_code("pos.invoice.serial") or ""
        return super().create(vals_list)
