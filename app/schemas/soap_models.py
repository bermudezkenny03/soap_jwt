from dataclasses import dataclass


@dataclass
class SoapConfig:
    base_url: str
    login_action: str
    service_action: str
    auth_namespace: str
    service_namespace: str
    soapenv_namespace: str
    username: str
    password: str
    token_location: str = "http_header"  # http_header | soap_header
    verify_ssl: bool = True
