import jwt
from jwt import DecodeError

from app.clients.soap_client import SoapClient


class AuthService:
    def __init__(self, client: SoapClient):
        self.client = client

    def get_token(self) -> str:
        return self.client.login()

    def inspect_token(self) -> dict:
        token = self.client.token or self.client.login()
        try:
            return jwt.decode(token, options={"verify_signature": False})
        except DecodeError:
            return {"raw_token": token, "note": "No parece un JWT decodificable"}
