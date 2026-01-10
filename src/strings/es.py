class Strings:
    
    LANGUAGE_NAME = "Español"
    
    # Placeholders & Labels
    URL_PLACEHOLDER = "Pega la URL del video o audio"
    FOLDER_PLACEHOLDER = "Selecciona la carpeta para guardar"
    STATUS_WAITING = "Esperando..."
    STATUS_DOWNLOADING = "Descargando..."
    
    STATUS_STOPPED = "Detenido"
    STATUS_DONE = "Listo"
    STATUS_ERROR = "Error"
    
    QUALITY_BEST = "Mejor"
    QUALITY_MEDIUM = "Medio"
    QUALITY_WORST = "Peor"

    STATUS_DOWNLOADING_PROGRESS = "Estado: {progress:.1f}% Velocidad: {speed} ETA: {eta}"
    STATUS_PLAYLIST_PROGRESS = "Lista de reproducción: video {current} de {total} ({percent:.1f}%)"
    
    LOG_MOVE_SUCCESS = "Archivo movido correctamente a: {output_path}"
    LOG_MOVE_ERROR = "Error moviendo el archivo: {error}"
    LOG_FILE_NOT_FOUND = "Error: Archivo final no encontrado en la carpeta temporal."
    LOG_CRITICAL_ERROR = "Error crítico: {error}"
    LOG_DOWNLOAD_ERROR = "Error al descargar yt-dlp" 
    
    # Buttons
    BTN_AUDIO = "Audio"
    BTN_VIDEO = "Video"
    BTN_START = "Iniciar"
    BTN_STOP = "Detener"
    BTN_CLEAR = "Borrar"
    BTN_THEME = "Tema"

    # Options
    BTN_SETTINGS = "Opciones"
    BTN_BACK = "Atrás"            
    SETTINGS_TITLE = "Versión 1.1.0"
    SETTINGS_THEME = "Tema"
    SETTINGS_LANGUAGE = "Idioma"
    SETTINGS_CHECK_UPDATES_GROUP = "Comprobar actualizaciones de yt-dlp"
    SETTINGS_THEME_LIGHT = "Claro"
    SETTINGS_THEME_DARK = "Oscuro"
    SETTINGS_UPDATES_ON = "Activar"
    SETTINGS_UPDATES_OFF = "Desactivar"
    MSG_ERROR_NO_DATA = "Selecciona carpeta + pega URL"

    # Yt_dlp check
    LOG_UPDATE_CHECK_START = "Comprobando versión de yt-dlp..."
    LOG_UPDATE_DLP_NOT_FOUND = "Error: yt-dlp no encontrado en el sistema."
    LOG_UPDATE_DLP_NEW_AVAILABLE = "IMPORTANTE: ¡Nueva versión de yt-dlp disponible!"
    LOG_UPDATE_DLP_YOUR_VERSION = "Tu"
    LOG_UPDATE_DLP_IS_ACTUAL = "yt-dlp está actualizado. Versión"
    LOG_UPDATE_DLP_VERSION_INSTALLED = "Versión de yt-dlp instalada"
    LOG_UPDATE_DLP_LATEST = "Última"
    LOG_UPDATE_CHECK_FAILED_NETWORK = "Atención: No se pudo conectar al servidor de actualizaciones (error de red).\n(Ignora y continúa)"
    LOG_UPDATE_CHECK_ERROR = "Error crítico al comprobar la versión"

    # ffmpeg check
    WARN_FFMPEG_MISSING = "ADVERTENCIA: FFmpeg no encontrado! Conversión imposible. Por favor, instala FFmpeg en PATH."
    
    # Dialogs
    DIALOG_SELECT_FOLDER = "Seleccionar carpeta"
    MSG_ERROR_TITLE = "Error"
    MSG_HISTORY_START = "Descargando desde: {}"

    # NEW KEYS (Translate these keys into your language)
    SETTINGS_COOKIES_GROUP = "Cookies File"
    BTN_SELECT_COOKIES_FILE = "Select .txt file"
    BTN_CLEAR_COOKIES_FILE = "Clear Path"
    COOKIES_FILE_PLACEHOLDER = "Path to cookies file (Netscape format)"
    COOKIES_FILE_FILTER = "Cookies Files (*.txt);;All Files (*.*)"
    SETTINGS_PROXY_GROUP = "Proxy (Socks5/HTTP)"
    PROXY_INPUT_PLACEHOLDER = "Enter proxy URL (e.g., http://user:pass@ip:port)"
