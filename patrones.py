# patrones.py
# Diccionario escalable de secretos y credenciales

PATRONES = {
    # --- Proveedores de Nube ---
    "AWS Access Key": r"AKIA[0-9A-Z]{16}",
    "AWS Secret Key": r"(?i)aws_(secret|key|access|token).*[=:][\s'\"]*[A-Za-z0-9/+=]{40}",
    "Google Cloud API": r"AIza[0-9A-Za-z-_]{35}",
    "Azure Shared Access Signature": r"sig=[a-zA-Z0-9%]{40,}",

    # --- Comunicación y Notificaciones ---
    "Discord Token": r"[\w-]{24}\.[\w-]{6}\.[\w-]{27,}",
    "Telegram Bot Token": r"\d{9,10}:[a-zA-Z0-9_-]{35}",
    "Slack Webhook": r"https://hooks.slack.com/services/T[a-zA-Z0-9_]{8}/B[a-zA-Z0-9_]{8}/[a-zA-Z0-9_]{24}",

    # --- Bases de Datos y Conexiones ---
    "MongoDB Connection String": r"mongodb(\+srv)?://[\w%]+:[\w%]+@[\w.-]+",
    "PostgreSQL/MySQL URL": r"(postgres|mysql)://[\w%]+:[\w%]+@[\w.-]+:\d+/\w+",
    "Redis Password": r"(?i)redis.*password[\s:=]+['\"]?([a-zA-Z0-9@#$%^&*]{4,})['\"]?",

    # --- Desarrollo y Repositorios ---
    "GitHub Personal Access Token": r"ghp_[a-zA-Z0-9]{36}",
    "GitLab Personal Access Token": r"glpat-[a-zA-Z0-9\-]{20}",
    "Heroku API Key": r"[hH][eE][rR][oO][kK][uU].*[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}",

    # --- Credenciales Genéricas (Sensibilidad Alta) ---
    "Clave en variable (.env)": r"(?i)(DB_PASS|DATABASE_URL|SECRET_KEY|AUTH_TOKEN|JWT_SECRET)\s*[:=]\s*['\"]?([a-zA-Z0-9@#$%^&*]{4,})['\"]?",
    "SSH Private Key": r"-----BEGIN RSA PRIVATE KEY-----",
    "Archivo PFX/P12": r"-----BEGIN PKCS12-----"
}