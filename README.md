# SOAP + JWT en Python

Proyecto base para consumir un servicio SOAP que hace login y devuelve un token JWT o similar.

## Estructura

- `app/core/config.py`: carga de configuración
- `app/core/exceptions.py`: excepciones personalizadas
- `app/clients/soap_client.py`: cliente SOAP principal
- `app/services/auth_service.py`: login y manejo de token
- `app/services/user_service.py`: ejemplo de servicio autenticado
- `app/schemas/soap_models.py`: modelos de configuración
- `main.py`: punto de entrada

## Instalación

```bash
python -m venv .venv
source .venv/bin/activate  # Linux / macOS
# .venv\\Scripts\\activate   # Windows
pip install -r requirements.txt
cp .env.example .env
```

## Ejecución

```bash
python main.py
```

## Ajustes importantes

En `.env` cambia:

- URL del servicio SOAP
- namespaces reales
- acciones SOAP reales
- usuario y contraseña
- `TOKEN_LOCATION`:
  - `http_header` para `Authorization: Bearer <token>`
  - `soap_header` para mandar token dentro del header SOAP

## Nota

Debes adaptar los nombres XML de:

- `LoginRequest`
- `GetUserInfoRequest`
- `token`
- `userId`

porque cada proveedor SOAP usa nombres distintos.
