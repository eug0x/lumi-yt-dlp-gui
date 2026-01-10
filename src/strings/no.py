class Strings:
    
    LANGUAGE_NAME = "Norsk"
    
    # Placeholders & Labels
    URL_PLACEHOLDER = "Lim inn video- eller lyd-URL"
    FOLDER_PLACEHOLDER = "Velg mappe for lagring"
    STATUS_WAITING = "Venter..."
    STATUS_DOWNLOADING = "Laster ned..."
    
    STATUS_STOPPED = "Stoppet"
    STATUS_DONE = "Ferdig"
    STATUS_ERROR = "Feil"
    
    QUALITY_BEST = "Beste"
    QUALITY_MEDIUM = "Middels"
    QUALITY_WORST = "Dårligste"

    STATUS_DOWNLOADING_PROGRESS = "Status: {progress:.1f}% Hastighet: {speed} ETA: {eta}"
    STATUS_PLAYLIST_PROGRESS = "Spilleliste: video {current} av {total} ({percent:.1f}%)"
    
    LOG_MOVE_SUCCESS = "Filen ble flyttet til: {output_path}"
    LOG_MOVE_ERROR = "Feil ved flytting av fil: {error}"
    LOG_FILE_NOT_FOUND = "Feil: Sluttfil ikke funnet i midlertidig mappe."
    LOG_CRITICAL_ERROR = "Kritisk feil: {error}"
    LOG_DOWNLOAD_ERROR = "Feil ved nedlasting av yt-dlp" 
    
    # Buttons
    BTN_AUDIO = "Lyd"
    BTN_VIDEO = "Video"
    BTN_START = "Start"
    BTN_STOP = "Stopp"
    BTN_CLEAR = "Tøm"
    BTN_THEME = "Tema"

    # Options
    BTN_SETTINGS = "Alternativer"
    BTN_BACK = "Tilbake"            
    SETTINGS_TITLE = "Versjon 1.1.0"
    SETTINGS_THEME = "Tema"
    SETTINGS_LANGUAGE = "Språk"
    SETTINGS_CHECK_UPDATES_GROUP = "Sjekk for yt-dlp oppdateringer"
    SETTINGS_THEME_LIGHT = "Lys"
    SETTINGS_THEME_DARK = "Mørk"
    SETTINGS_UPDATES_ON = "Aktiver"
    SETTINGS_UPDATES_OFF = "Deaktiver"
    MSG_ERROR_NO_DATA = "Velg mappe + lim inn URL"

    # Yt_dlp check
    LOG_UPDATE_CHECK_START = "Sjekker yt-dlp versjon..."
    LOG_UPDATE_DLP_NOT_FOUND = "Feil: yt-dlp ikke funnet i systemet."
    LOG_UPDATE_DLP_NEW_AVAILABLE = "VIKTIG: Ny yt-dlp versjon tilgjengelig!"
    LOG_UPDATE_DLP_YOUR_VERSION = "Din"
    LOG_UPDATE_DLP_IS_ACTUAL = "yt-dlp er oppdatert. Versjon"
    LOG_UPDATE_DLP_VERSION_INSTALLED = "Installert yt-dlp versjon"
    LOG_UPDATE_DLP_LATEST = "Nyeste"
    LOG_UPDATE_CHECK_FAILED_NETWORK = "Advarsel: Kunne ikke koble til oppdateringsserver (nettverksfeil).\n(Ignorer og fortsett)"
    LOG_UPDATE_CHECK_ERROR = "Kritisk feil ved versjonskontroll"

    # ffmpeg check
    WARN_FFMPEG_MISSING = "ADVARSEL: FFmpeg ikke funnet! Konvertering umulig. Installer FFmpeg i PATH."
    
    # Dialogs
    DIALOG_SELECT_FOLDER = "Velg mappe"
    MSG_ERROR_TITLE = "Feil"
    MSG_HISTORY_START = "Laster ned fra: {}"

    # NEW KEYS (Translate these keys into your language)
    SETTINGS_COOKIES_GROUP = "Cookies File"
    BTN_SELECT_COOKIES_FILE = "Select .txt file"
    BTN_CLEAR_COOKIES_FILE = "Clear Path"
    COOKIES_FILE_PLACEHOLDER = "Path to cookies file (Netscape format)"
    COOKIES_FILE_FILTER = "Cookies Files (*.txt);;All Files (*.*)"
    SETTINGS_PROXY_GROUP = "Proxy (Socks5/HTTP)"
    PROXY_INPUT_PLACEHOLDER = "Enter proxy URL (e.g., http://user:pass@ip:port)"
