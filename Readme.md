# 🛡️ Leaks-Finder (Python CLI)

Una herramienta potente y escalable para detectar leaks de credenciales y secretos en archivos locales. Ideal para auditorías rápidas y prevención de fuga de datos en repositorios de desarrollo.

## ✨ Características
- **Detección Multicloud**: Encuentra llaves de AWS, Google Cloud y Azure.
- **Tokens de Mensajería**: Escanea tokens de Discord, Telegram y Slack.
- **Seguridad de DB**: Detecta strings de conexión a MongoDB, PostgreSQL, Redis y más.
- **Multiplataforma**: Funciona en Linux (Parrot/Kali), Windows y macOS.
- **Reportes**: Opción para guardar resultados en un archivo `.log`.

## 🚀 Instalación (Linux)
Para instalarlo de forma global en tu sistema:
1. Clona el repositorio.
2. Crea el binario con PyInstaller.
3. Mueve el archivo a `/usr/local/bin/`:
   ```bash
   sudo cp dist/leaks-finder /usr/local/bin/

🛠️ Uso
Escanear la carpeta actual:
leaks-finder .

Escanear y guardar reporte:
leaks-finder /ruta/al/proyecto -o

Ver ayuda:
leaks-finder --help

🤝 Contribuir
¡Este proyecto es de la comunidad! Para agregar nuevos patrones, simplemente edita el diccionario en patrones.py.