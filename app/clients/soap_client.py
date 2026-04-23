from __future__ import annotations

import xml.etree.ElementTree as ET
from typing import Optional

import requests

from app.core.exceptions import SoapFaultError, TokenNotFoundError
from app.schemas.soap_models import SoapConfig


class SoapClient:
    def __init__(self, config: SoapConfig):
        self.config = config
        self.session = requests.Session()
        self.session.headers.update({
            "Content-Type": "text/xml; charset=utf-8"
        })
        self.token: Optional[str] = None

    @property
    def namespaces(self) -> dict[str, str]:
        return {
            "soapenv": self.config.soapenv_namespace,
            "auth": self.config.auth_namespace,
            "ser": self.config.service_namespace,
        }

    def _build_envelope(self, body_xml: str, header_xml: str = "") -> str:
        return f"""<?xml version="1.0" encoding="utf-8"?>
<soapenv:Envelope
    xmlns:soapenv="{self.config.soapenv_namespace}"
    xmlns:auth="{self.config.auth_namespace}"
    xmlns:ser="{self.config.service_namespace}">
   <soapenv:Header>
      {header_xml}
   </soapenv:Header>
   <soapenv:Body>
      {body_xml}
   </soapenv:Body>
</soapenv:Envelope>"""

    def _parse_xml(self, xml_text: str) -> ET.Element:
        root = ET.fromstring(xml_text)
        fault = root.find(".//soapenv:Fault", self.namespaces)
        if fault is not None:
            fault_string = fault.findtext("faultstring") or "SOAP Fault sin detalle"
            raise SoapFaultError(fault_string)
        return root

    def _extract_token(self, xml_text: str) -> str:
        root = self._parse_xml(xml_text)

        candidates = [
            ".//auth:token",
            ".//auth:jwt",
            ".//token",
            ".//jwt",
        ]

        for path in candidates:
            node = root.find(path, self.namespaces)
            if node is not None and node.text:
                return node.text.strip()

        raise TokenNotFoundError("No se encontró token/jwt en la respuesta SOAP")

    def _auth_header_xml(self) -> str:
        if not self.token:
            return ""
        return f"""
<auth:AuthHeader>
   <auth:token>{self.token}</auth:token>
</auth:AuthHeader>
""".strip()

    def post(self, envelope: str, soap_action: str, use_auth: bool = False) -> requests.Response:
        headers = {
            "SOAPAction": soap_action,
        }

        if use_auth and self.token and self.config.token_location == "http_header":
            headers["Authorization"] = f"Bearer {self.token}"

        response = self.session.post(
            self.config.base_url,
            data=envelope.encode("utf-8"),
            headers=headers,
            timeout=30,
            verify=self.config.verify_ssl,
        )
        response.raise_for_status()
        return response

    def login(self) -> str:
        body_xml = f"""
<auth:LoginRequest>
   <auth:username>{self.config.username}</auth:username>
   <auth:password>{self.config.password}</auth:password>
</auth:LoginRequest>
""".strip()

        envelope = self._build_envelope(body_xml=body_xml)
        response = self.post(envelope=envelope, soap_action=self.config.login_action)
        self.token = self._extract_token(response.text)
        return self.token

    def send_authenticated_request(self, body_xml: str, soap_action: str) -> str:
        if not self.token:
            self.login()

        header_xml = self._auth_header_xml() if self.config.token_location == "soap_header" else ""
        envelope = self._build_envelope(body_xml=body_xml, header_xml=header_xml)

        response = self.post(envelope=envelope, soap_action=soap_action, use_auth=True)
        return response.text
