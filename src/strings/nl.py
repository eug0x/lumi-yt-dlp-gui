class Strings:
    
    LANGUAGE_NAME = "Nederlands"
    
    # Placeholders & Labels
    URL_PLACEHOLDER = "Plak video- of audio-URL"
    FOLDER_PLACEHOLDER = "Kies map om op te slaan"
    STATUS_WAITING = "Wachten..."
    STATUS_DOWNLOADING = "Bezig met downloaden..."
    
    STATUS_STOPPED = "Gestopt"
    STATUS_DONE = "Klaar"
    STATUS_ERROR = "Fout"
    
    QUALITY_BEST = "Beste"
    QUALITY_MEDIUM = "Gemiddeld"
    QUALITY_WORST = "Slechtste"

    STATUS_DOWNLOADING_PROGRESS = "Status: {progress:.1f}% Snelheid: {speed} ETA: {eta}"
    STATUS_PLAYLIST_PROGRESS = "Afspellijst: video {current} van {total} ({percent:.1f}%)"
    
    LOG_MOVE_SUCCESS = "Bestand succesvol verplaatst naar: {output_path}"
    LOG_MOVE_ERROR = "Fout bij verplaatsen van bestand: {error}"
    LOG_FILE_NOT_FOUND = "Fout: eindbestand niet gevonden in tijdelijke map."
    LOG_CRITICAL_ERROR = "Kritieke fout: {error}"
    LOG_DOWNLOAD_ERROR = "yt-dlp downloadfout" 
    
    # Buttons
    BTN_AUDIO = "Audio"
    BTN_VIDEO = "Video"
    BTN_START = "Start"
    BTN_STOP = "Stop"
    BTN_CLEAR = "Wissen"
    BTN_THEME = "Thema"

    # Options
    BTN_SETTINGS = "Opties"
    BTN_BACK = "Terug"            
    SETTINGS_TITLE = "Versie 1.1.0"
    SETTINGS_THEME = "Thema"
    SETTINGS_LANGUAGE = "Taal"
    SETTINGS_CHECK_UPDATES_GROUP = "Controleer yt-dlp updates"
    SETTINGS_THEME_LIGHT = "Licht"
    SETTINGS_THEME_DARK = "Donker"
    SETTINGS_UPDATES_ON = "Inschakelen"
    SETTINGS_UPDATES_OFF = "Uitschakelen"
    MSG_ERROR_NO_DATA = "Kies map + plak URL"

    # Yt_dlp check
    LOG_UPDATE_CHECK_START = "Controleer yt-dlp versie..."
    LOG_UPDATE_DLP_NOT_FOUND = "Fout: yt-dlp niet gevonden in het systeem."
    LOG_UPDATE_DLP_NEW_AVAILABLE = "BELANGRIJK: Nieuwe versie van yt-dlp beschikbaar!"
    LOG_UPDATE_DLP_YOUR_VERSION = "Jouw"
    LOG_UPDATE_DLP_IS_ACTUAL = "yt-dlp is actueel. Versie"
    LOG_UPDATE_DLP_VERSION_INSTALLED = "Geïnstalleerde yt-dlp versie"
    LOG_UPDATE_DLP_LATEST = "Laatste"
    LOG_UPDATE_CHECK_FAILED_NETWORK = "Waarschuwing: Kan geen verbinding maken met update-server (netwerkfout).\n(Ignoreer en ga door)"
    LOG_UPDATE_CHECK_ERROR = "Kritieke fout bij versiecontrole"

    # ffmpeg check
    WARN_FFMPEG_MISSING = "WAARSCHUWING: FFmpeg niet gevonden! Conversie onmogelijk. Installeer FFmpeg in PATH."
    
    # Dialogs
    DIALOG_SELECT_FOLDER = "Selecteer map"
    MSG_ERROR_TITLE = "Fout"
    MSG_HISTORY_START = "Downloaden van: {}"

    # NEW KEYS (Translate these keys into your language)
    SETTINGS_COOKIES_GROUP = "Cookies File"
    BTN_SELECT_COOKIES_FILE = "Select .txt file"
    BTN_CLEAR_COOKIES_FILE = "Clear Path"
    COOKIES_FILE_PLACEHOLDER = "Path to cookies file (Netscape format)"
    COOKIES_FILE_FILTER = "Cookies Files (*.txt);;All Files (*.*)"
    SETTINGS_PROXY_GROUP = "Proxy (Socks5/HTTP)"
    PROXY_INPUT_PLACEHOLDER = "Enter proxy URL (e.g., http://user:pass@ip:port)"
