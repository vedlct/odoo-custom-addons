from odoo import api, SUPERUSER_ID

def post_init_hook(env):
    # Backfill serials for ALL existing POS orders in creation order
    env = api.Environment(env.cr, SUPERUSER_ID, {})
    seq = env["ir.sequence"]
    orders = env["pos.order"].with_context(active_test=False).search([], order="create_date asc, id asc")
    for order in orders:
        if not order.invoice_serial:
            order.invoice_serial = seq.next_by_code("pos.invoice.serial") or ""
