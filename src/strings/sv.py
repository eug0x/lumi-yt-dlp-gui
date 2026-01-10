class Strings:
    
    LANGUAGE_NAME = "Svenska"
    
    # Placeholders & Labels
    URL_PLACEHOLDER = "Klistra in video- eller ljud-URL"
    FOLDER_PLACEHOLDER = "Välj mapp för att spara"
    STATUS_WAITING = "Väntar..."
    STATUS_DOWNLOADING = "Laddar ner..."
    
    STATUS_STOPPED = "Stoppad"
    STATUS_DONE = "Klar"
    STATUS_ERROR = "Fel"
    
    QUALITY_BEST = "Bäst"
    QUALITY_MEDIUM = "Medium"
    QUALITY_WORST = "Sämst"

    STATUS_DOWNLOADING_PROGRESS = "Status: {progress:.1f}% Hastighet: {speed} ETA: {eta}"
    STATUS_PLAYLIST_PROGRESS = "Spellista: video {current} av {total} ({percent:.1f}%)"
    
    LOG_MOVE_SUCCESS = "Filen flyttades framgångsrikt till: {output_path}"
    LOG_MOVE_ERROR = "Fel vid flytt av fil: {error}"
    LOG_FILE_NOT_FOUND = "Fel: Slutfil hittades inte i temporär mapp."
    LOG_CRITICAL_ERROR = "Kritiskt fel: {error}"
    LOG_DOWNLOAD_ERROR = "yt-dlp nedladdningsfel" 
    
    # Buttons
    BTN_AUDIO = "Ljud"
    BTN_VIDEO = "Video"
    BTN_START = "Start"
    BTN_STOP = "Stoppa"
    BTN_CLEAR = "Rensa"
    BTN_THEME = "Tema"

    # Options
    BTN_SETTINGS = "Alternativ"
    BTN_BACK = "Tillbaka"            
    SETTINGS_TITLE = "Version 1.1.0"
    SETTINGS_THEME = "Tema"
    SETTINGS_LANGUAGE = "Språk"
    SETTINGS_CHECK_UPDATES_GROUP = "Kontrollera yt-dlp uppdateringar"
    SETTINGS_THEME_LIGHT = "Ljus"
    SETTINGS_THEME_DARK = "Mörk"
    SETTINGS_UPDATES_ON = "Aktivera"
    SETTINGS_UPDATES_OFF = "Inaktivera"
    MSG_ERROR_NO_DATA = "Välj mapp + klistra in URL"

    # Yt_dlp check
    LOG_UPDATE_CHECK_START = "Kontrollerar yt-dlp version..."
    LOG_UPDATE_DLP_NOT_FOUND = "Fel: yt-dlp hittades inte i systemet."
    LOG_UPDATE_DLP_NEW_AVAILABLE = "VIKTIGT: Ny version av yt-dlp tillgänglig!"
    LOG_UPDATE_DLP_YOUR_VERSION = "Din"
    LOG_UPDATE_DLP_IS_ACTUAL = "yt-dlp är uppdaterad. Version"
    LOG_UPDATE_DLP_VERSION_INSTALLED = "Installerad yt-dlp version"
    LOG_UPDATE_DLP_LATEST = "Senaste"
    LOG_UPDATE_CHECK_FAILED_NETWORK = "Varning: Kunde inte ansluta till uppdateringsservern (nätverksfel).\n(Ignorera och fortsätt)"
    LOG_UPDATE_CHECK_ERROR = "Kritiskt fel vid versionskontroll"

    # ffmpeg check
    WARN_FFMPEG_MISSING = "VARNING: FFmpeg hittades inte! Konvertering omöjlig. Installera FFmpeg i PATH."
    
    # Dialogs
    DIALOG_SELECT_FOLDER = "Välj mapp"
    MSG_ERROR_TITLE = "Fel"
    MSG_HISTORY_START = "Laddar ner från: {}"

    # NEW KEYS (Translate these keys into your language)
    SETTINGS_COOKIES_GROUP = "Cookies File"
    BTN_SELECT_COOKIES_FILE = "Select .txt file"
    BTN_CLEAR_COOKIES_FILE = "Clear Path"
    COOKIES_FILE_PLACEHOLDER = "Path to cookies file (Netscape format)"
    COOKIES_FILE_FILTER = "Cookies Files (*.txt);;All Files (*.*)"
    SETTINGS_PROXY_GROUP = "Proxy (Socks5/HTTP)"
    PROXY_INPUT_PLACEHOLDER = "Enter proxy URL (e.g., http://user:pass@ip:port)"
