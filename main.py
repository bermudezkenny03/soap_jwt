from app.clients.soap_client import SoapClient
from app.core.config import get_settings
from app.core.exceptions import SoapClientError
from app.services.auth_service import AuthService
from app.services.user_service import UserService



def main() -> None:
    settings = get_settings()

    client = SoapClient(settings)
    auth_service = AuthService(client)
    user_service = UserService(client)

    try:
        token = auth_service.get_token()
        print("Token obtenido correctamente")
        print(token)

        token_info = auth_service.inspect_token()
        print("Payload del token:")
        print(token_info)

        response_xml = user_service.get_user_info("12345")
        print("Respuesta SOAP autenticada:")
        print(response_xml)

        parsed = user_service.extract_simple_fields(response_xml)
        if parsed:
            print("Campos extraídos:")
            print(parsed)

    except SoapClientError as exc:
        print(f"Error SOAP controlado: {exc}")
    except Exception as exc:
        print(f"Error no controlado: {exc}")


if __name__ == "__main__":
    main()
