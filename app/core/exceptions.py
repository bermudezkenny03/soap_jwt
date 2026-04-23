class SoapClientError(Exception):
    """Error base del cliente SOAP."""


class AuthenticationError(SoapClientError):
    """Error de autenticación."""


class TokenNotFoundError(AuthenticationError):
    """No se encontró el token en la respuesta SOAP."""


class SoapFaultError(SoapClientError):
    """El servicio respondió con un SOAP Fault."""
