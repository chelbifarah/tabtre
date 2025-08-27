import os
import ssl
import xmlrpc.client
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class OdooConnection:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialize()
        return cls._instance

    def _initialize(self):
        self.url = os.getenv("ODOO_URL")
        self.db = os.getenv("ODOO_DB")
        self.username = os.getenv("ODOO_USERNAME")
        self.password = os.getenv("ODOO_PASSWORD")
        context = ssl._create_unverified_context()
        self.common = xmlrpc.client.ServerProxy(
            f"{self.url}/xmlrpc/2/common", context=context
        )
        self.models = xmlrpc.client.ServerProxy(
            f"{self.url}/xmlrpc/2/object", context=context
        )
        self.uid = self.common.authenticate(self.db, self.username, self.password, {})

        if not self.uid:
            raise Exception("Authentication failed")

    def get_uid(self):
        return self.uid

    def get_models(self):
        return self.models
    
    def test_connection(self):
        try:
            server_version = self.common.version()
            return {
                "status": "success",
                "message": "Connexion établie avec succès",
                "server_version": server_version,
                "user_id": self.uid
            }
        except Exception as e:
            return {
                "status": "error",
                "message": f"Erreur de connexion: {str(e)}"
            }