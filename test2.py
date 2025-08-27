
from auth.odoo_connection import OdooConnection
from fastapi import FastAPI, Request
from pydantic import BaseModel

app = FastAPI()

odoo_conn = OdooConnection()
uid = odoo_conn.get_uid()
models = odoo_conn.get_models()
db = odoo_conn.db
password = odoo_conn.password

fields = models.execute_kw(
    db, uid, password,
    'stock.picking', 'fields_get',
    [], {'attributes': ['selection']}
)

# Les valeurs possibles du champ 'state'
print(fields['state']['selection'])

fields = models.execute_kw(
    db, uid, password,
    'sale.order', 'fields_get',
    [], {'attributes': ['selection']}
)

# Afficher les valeurs possibles de 'invoice_status'
print(fields['invoice_status']['selection'])
print("-------------------------------\n")
fields = models.execute_kw(
    db, uid, password,
    'sale.order', 'fields_get',
    [], {'attributes': ['selection']}
)

# Afficher les valeurs possibles de 'invoice_status'
print(fields['delivery_state']['selection'])

print("-------------------------------\n")
fields = models.execute_kw(
    db, uid, password,
    'account.move', 'fields_get',
    [], {'attributes': ['selection']}
)

# Afficher toutes les clés disponibles
print("Champs disponibles :", fields.keys())
print('\n')
# Exemple : afficher les valeurs possibles pour 'state' (statut de la facture)
print("Valeurs possibles pour 'state' :", fields['state']['selection'])
print('\n')
# Exemple : afficher les valeurs possibles pour 'payment_state' (état du paiement)
print("Valeurs possibles pour 'payment_state' :", fields['payment_state']['selection'])
print('\n')
# Exemple : afficher les valeurs possibles pour 'move_type' (type de facture)
print("Valeurs possibles pour 'move_type' :", fields['move_type']['selection'])