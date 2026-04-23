import xml.etree.ElementTree as ET

from app.clients.soap_client import SoapClient


class UserService:
    def __init__(self, client: SoapClient):
        self.client = client

    def get_user_info(self, user_id: str) -> str:
        body_xml = f"""
<ser:GetUserInfoRequest>
   <ser:userId>{user_id}</ser:userId>
</ser:GetUserInfoRequest>
""".strip()

        return self.client.send_authenticated_request(
            body_xml=body_xml,
            soap_action=self.client.config.service_action,
        )

    def extract_simple_fields(self, xml_text: str) -> dict:
        root = ET.fromstring(xml_text)
        data = {}
        for tag in ["name", "email", "status"]:
            node = root.find(f".//{tag}")
            if node is not None and node.text:
                data[tag] = node.text.strip()
        return data
