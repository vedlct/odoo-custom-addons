/** @odoo-module **/

import { patch } from "@web/core/utils/patch";
import { PaymentScreen } from "@point_of_sale/app/screens/payment_screen/payment_screen";
import { Order } from "@point_of_sale/app/store/models";

/**
 * Reserve an invoice serial from the server BEFORE validating/printing,
 * so it can appear on the receipt immediately.
 */
patch(PaymentScreen.prototype, {
    async validateOrder(isForceValidate) {
        const order = this.currentOrder;

        // Reserve a serial only once, for orders that don't have it yet.
        if (order && !order.invoice_serial) {
            try {
                const orm = this.env.services.orm;
                const serial = await orm.call("pos.order", "get_next_invoice_serial", []);
                order.invoice_serial = serial || "";
            } catch (e) {
                // If server call fails, do not block payment validation.
                console.warn("POS Invoice Serial: failed to reserve serial", e);
            }
        }

        return await super.validateOrder(...arguments);
    },
});

/**
 * Persist invoice_serial in POS order JSON and expose it to the receipt renderer.
 */
patch(Order.prototype, {
    export_as_JSON() {
        const json = super.export_as_JSON(...arguments);
        json.invoice_serial = this.invoice_serial || "";
        return json;
    },
    init_from_JSON(json) {
        super.init_from_JSON(...arguments);
        this.invoice_serial = json.invoice_serial || "";
    },
    export_for_printing() {
        const data = super.export_for_printing(...arguments);
        // Custom key to avoid collisions and to be explicit in receipt templates
        data.custom_invoice_serial = this.invoice_serial || "";
        return data;
    },
});
