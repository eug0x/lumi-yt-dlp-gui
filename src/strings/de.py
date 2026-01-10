class Strings:
    
    LANGUAGE_NAME = "Deutsch"
    
    # Placeholders & Labels
    URL_PLACEHOLDER = "Video- oder Audio-URL einfügen"
    FOLDER_PLACEHOLDER = "Ordner zum Speichern auswählen"
    STATUS_WAITING = "Warten..."
    STATUS_DOWNLOADING = "Herunterladen..."
    
    STATUS_STOPPED = "Gestoppt"
    STATUS_DONE = "Fertig"
    STATUS_ERROR = "Fehler"
    
    QUALITY_BEST = "Beste"
    QUALITY_MEDIUM = "Mittel"
    QUALITY_WORST = "Schlechteste"

    STATUS_DOWNLOADING_PROGRESS = "Status: {progress:.1f}% Geschwindigkeit: {speed} ETA: {eta}"
    STATUS_PLAYLIST_PROGRESS = "Playlist: Video {current} von {total} ({percent:.1f}%)"
    
    LOG_MOVE_SUCCESS = "Datei erfolgreich verschoben nach: {output_path}"
    LOG_MOVE_ERROR = "Fehler beim Verschieben der Datei: {error}"
    LOG_FILE_NOT_FOUND = "Fehler: Enddatei nicht im temporären Ordner gefunden."
    LOG_CRITICAL_ERROR = "Kritischer Fehler: {error}"
    LOG_DOWNLOAD_ERROR = "yt-dlp Download-Fehler" 
    
    # Buttons
    BTN_AUDIO = "Audio"
    BTN_VIDEO = "Video"
    BTN_START = "Start"
    BTN_STOP = "Stopp"
    BTN_CLEAR = "Löschen"
    BTN_THEME = "Thema"

    # Options
    BTN_SETTINGS = "Optionen"
    BTN_BACK = "Zurück"            
    SETTINGS_TITLE = "Version 1.1.0"
    SETTINGS_THEME = "Thema"
    SETTINGS_LANGUAGE = "Sprache"
    SETTINGS_CHECK_UPDATES_GROUP = "yt-dlp Updates prüfen"
    SETTINGS_THEME_LIGHT = "Hell"
    SETTINGS_THEME_DARK = "Dunkel"
    SETTINGS_UPDATES_ON = "Aktivieren"
    SETTINGS_UPDATES_OFF = "Deaktivieren"
    MSG_ERROR_NO_DATA = "Ordner auswählen + URL einfügen"

    # Yt_dlp check
    LOG_UPDATE_CHECK_START = "Überprüfe yt-dlp Version..."
    LOG_UPDATE_DLP_NOT_FOUND = "Fehler: yt-dlp nicht im System gefunden."
    LOG_UPDATE_DLP_NEW_AVAILABLE = "WICHTIG: Neue yt-dlp Version verfügbar!"
    LOG_UPDATE_DLP_YOUR_VERSION = "Ihre"
    LOG_UPDATE_DLP_IS_ACTUAL = "yt-dlp ist aktuell. Version"
    LOG_UPDATE_DLP_VERSION_INSTALLED = "yt-dlp Version installiert"
    LOG_UPDATE_DLP_LATEST = "Neueste"
    LOG_UPDATE_CHECK_FAILED_NETWORK = "Achtung: Verbindung zum Update-Server fehlgeschlagen (Netzwerkfehler).\n(Ignorieren und fortfahren)"
    LOG_UPDATE_CHECK_ERROR = "Kritischer Fehler bei der Versionsprüfung"

    # ffmpeg check
    WARN_FFMPEG_MISSING = "ACHTUNG: FFmpeg nicht gefunden! Konvertierung unmöglich. Bitte FFmpeg in PATH installieren."
    
    # Dialogs
    DIALOG_SELECT_FOLDER = "Ordner auswählen"
    MSG_ERROR_TITLE = "Fehler"
    MSG_HISTORY_START = "Herunterladen von: {}"

    # NEW KEYS (Translate these keys into your language)
    SETTINGS_COOKIES_GROUP = "Cookies File"
    BTN_SELECT_COOKIES_FILE = "Select .txt file"
    BTN_CLEAR_COOKIES_FILE = "Clear Path"
    COOKIES_FILE_PLACEHOLDER = "Path to cookies file (Netscape format)"
    COOKIES_FILE_FILTER = "Cookies Files (*.txt);;All Files (*.*)"
    SETTINGS_PROXY_GROUP = "Proxy (Socks5/HTTP)"
    PROXY_INPUT_PLACEHOLDER = "Enter proxy URL (e.g., http://user:pass@ip:port)"
