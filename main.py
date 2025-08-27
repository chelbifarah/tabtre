from auth.odoo_connection import OdooConnection
from fastapi import FastAPI, Request
from pydantic import BaseModel



class ReferenceRequest(BaseModel):
    ref: str

app = FastAPI()

odoo_conn = OdooConnection()
uid = odoo_conn.get_uid()
models = odoo_conn.get_models()
db = odoo_conn.db
password = odoo_conn.password


"""result_test = odoo_conn.test_connection()
if result_test["status"] == "success":
    print("✅", result_test["message"])
    print("➡️ Version du serveur :", result_test["server_version"])
    #print("➡️ UID connecté :", result_test["user_id"])
else:
    print("❌", result_test["message"])

"""
@app.post("/check_reference")
async def check_reference(body: ReferenceRequest):
    ref = body.ref

    # ---------------- Commande ----------------
    # ---------------- Commande ----------------
    order_ids = models.execute_kw(
        db, uid, password,
        'sale.order', 'search',
        [[('name', '=', ref)]]
    )

    if order_ids:
        orders = models.execute_kw(
            db, uid, password,
            'sale.order', 'read',
            [order_ids],
            {'fields': ['delivery_state']}
        )

        order = orders[0]
        delivery_state = order.get('delivery_state')

        # La commande est considérée retournée si delivery_state == 'returned'
        #is_returned = delivery_state == 'returned'

        return {
            'exists': True,
            'type': 'sale_order',
            'delivery_state': delivery_state
            
        }

    # ---------------- Facture (Vente / Achat) ----------------
    invoice_ids = models.execute_kw(
        db, uid, password,
        'account.move', 'search',
        [[('name', '=', ref)]]
    )

    if invoice_ids:
        invoices = models.execute_kw(
            db, uid, password,
            'account.move', 'read',
            [invoice_ids],
            {'fields': ['state', 'payment_state', 'move_type']}
        )
        invoice = invoices[0]
        move_type = invoice['move_type']

        if move_type in ['out_invoice', 'out_refund']:
            invoice_type = 'sale_invoice'
            result = {
                'exists': True,
                'type': invoice_type,
                'state': invoice['state'],
                'payment_state': invoice['payment_state']
            }
        elif move_type in ['in_invoice', 'in_refund']:
            invoice_type = 'purchase_invoice'
            result = {
                'exists': True,
                'type': invoice_type,
                'state': invoice['state']
            }
        return result

    # ---------------- Bon de livraison ----------------
    picking_ids = models.execute_kw(
        db, uid, password,
        'stock.picking', 'search',
        [[('name', '=', ref)]]
    )

    if picking_ids:
        pickings = models.execute_kw(
            db, uid, password,
            'stock.picking', 'read',
            [picking_ids],
            {'fields': ['state', 'picking_type_code']}
        )
        picking = pickings[0]

        return {
            'exists': True,
            'type': 'picking',
            'state': picking['state']
        }

    return {'exists': False}
