{
    "name": "POS Invoice Serial",
    "version": "17.0.1.0.4",
    "category": "Point of Sale",
    "summary": "Incremental invoice serial number for POS orders",
    "depends": ["point_of_sale"],
    "data": [
        "data/ir_sequence_data.xml",
        "views/pos_order_form_views.xml",
        "views/pos_order_tree_views.xml"
    ],
    "assets": {
        "point_of_sale._assets_pos": [
            "pos_invoice_serial/static/src/js/invoice_serial.js",
        ],
    },
    "post_init_hook": "post_init_hook",
    "installable": True,
    "license": "LGPL-3"
}
