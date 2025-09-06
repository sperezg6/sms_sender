# sms_sender

`sms_sender` es una herramienta para enviar mensajes SMS de manera sencilla y programática. Ideal para notificaciones automáticas, alertas o integraciones con otros sistemas.

## Características

- Envío de SMS a uno o varios destinatarios.
- Integración sencilla con proveedores de SMS.
- Fácil de configurar y usar.

## Instalación

Clona este repositorio y navega al directorio del proyecto:

```bash
git clone https://github.com/tu_usuario/sms_sender.git
cd sms_sender
```

Instala las dependencias necesarias:

```bash
# Si es un proyecto Python
pip install -r requirements.txt

# Si es un proyecto Node.js
npm install
```

## Uso

Ejemplo de uso básico:

```python
from sms_sender import send_sms

send_sms(
    to="+34123456789",
    message="¡Hola! Este es un mensaje de prueba."
)
```

O desde la línea de comandos:

```bash
python main.py --to "+34123456789" --message "Mensaje de prueba"
```

## Configuración

Configura tus credenciales y parámetros en el archivo `.env` o en el archivo de configuración correspondiente.

## Contribución

¡Las contribuciones son bienvenidas! Por favor, abre un issue o un pull request para sugerir mejoras o reportar errores.

## Licencia

Este proyecto está bajo la licencia MIT.