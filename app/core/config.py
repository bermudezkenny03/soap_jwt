import os
from dotenv import load_dotenv
from app.schemas.soap_models import SoapConfig


load_dotenv()


def _to_bool(value: str, default: bool = True) -> bool:
    if value is None:
        return default
    return value.strip().lower() in {"1", "true", "yes", "on"}



def get_settings() -> SoapConfig:
    return SoapConfig(
        base_url=os.getenv("SOAP_BASE_URL", ""),
        login_action=os.getenv("SOAP_LOGIN_ACTION", "Login"),
        service_action=os.getenv("SOAP_SERVICE_ACTION", "GetUserInfo"),
        auth_namespace=os.getenv("SOAP_AUTH_NAMESPACE", "http://tuempresa.com/auth"),
        service_namespace=os.getenv("SOAP_SERVICE_NAMESPACE", "http://tuempresa.com/service"),
        soapenv_namespace=os.getenv(
            "SOAPENV_NAMESPACE",
            "http://schemas.xmlsoap.org/soap/envelope/"
        ),
        username=os.getenv("SOAP_USERNAME", ""),
        password=os.getenv("SOAP_PASSWORD", ""),
        token_location=os.getenv("TOKEN_LOCATION", "http_header"),
        verify_ssl=_to_bool(os.getenv("VERIFY_SSL", "true"), True),
    )
