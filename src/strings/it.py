class Strings:
    
    LANGUAGE_NAME = "Italiano"
    
    # Placeholders & Labels
    URL_PLACEHOLDER = "Incolla l'URL del video o audio"
    FOLDER_PLACEHOLDER = "Seleziona la cartella per salvare"
    STATUS_WAITING = "In attesa..."
    STATUS_DOWNLOADING = "Download in corso..."
    
    STATUS_STOPPED = "Interrotto"
    STATUS_DONE = "Completato"
    STATUS_ERROR = "Errore"
    
    QUALITY_BEST = "Migliore"
    QUALITY_MEDIUM = "Media"
    QUALITY_WORST = "Peggiore"

    STATUS_DOWNLOADING_PROGRESS = "Stato: {progress:.1f}% Velocità: {speed} ETA: {eta}"
    STATUS_PLAYLIST_PROGRESS = "Playlist: video {current} di {total} ({percent:.1f}%)"
    
    LOG_MOVE_SUCCESS = "File spostato con successo in: {output_path}"
    LOG_MOVE_ERROR = "Errore nello spostamento del file: {error}"
    LOG_FILE_NOT_FOUND = "Errore: file finale non trovato nella cartella temporanea."
    LOG_CRITICAL_ERROR = "Errore critico: {error}"
    LOG_DOWNLOAD_ERROR = "Errore download yt-dlp" 
    
    # Buttons
    BTN_AUDIO = "Audio"
    BTN_VIDEO = "Video"
    BTN_START = "Avvia"
    BTN_STOP = "Ferma"
    BTN_CLEAR = "Cancella"
    BTN_THEME = "Tema"

    # Options
    BTN_SETTINGS = "Opzioni"
    BTN_BACK = "Indietro"            
    SETTINGS_TITLE = "Versione 1.1.0"
    SETTINGS_THEME = "Tema"
    SETTINGS_LANGUAGE = "Lingua"
    SETTINGS_CHECK_UPDATES_GROUP = "Controlla aggiornamenti yt-dlp"
    SETTINGS_THEME_LIGHT = "Chiaro"
    SETTINGS_THEME_DARK = "Scuro"
    SETTINGS_UPDATES_ON = "Attiva"
    SETTINGS_UPDATES_OFF = "Disattiva"
    MSG_ERROR_NO_DATA = "Seleziona cartella + incolla URL"

    # Yt_dlp check
    LOG_UPDATE_CHECK_START = "Controllo versione yt-dlp..."
    LOG_UPDATE_DLP_NOT_FOUND = "Errore: yt-dlp non trovato nel sistema."
    LOG_UPDATE_DLP_NEW_AVAILABLE = "IMPORTANTE: Nuova versione di yt-dlp disponibile!"
    LOG_UPDATE_DLP_YOUR_VERSION = "La tua"
    LOG_UPDATE_DLP_IS_ACTUAL = "yt-dlp è aggiornato. Versione"
    LOG_UPDATE_DLP_VERSION_INSTALLED = "Versione yt-dlp installata"
    LOG_UPDATE_DLP_LATEST = "Ultima"
    LOG_UPDATE_CHECK_FAILED_NETWORK = "Attenzione: impossibile connettersi al server aggiornamenti (errore di rete).\n(Ignora e continua)"
    LOG_UPDATE_CHECK_ERROR = "Errore critico durante il controllo versione"

    # ffmpeg check
    WARN_FFMPEG_MISSING = "ATTENZIONE: FFmpeg non trovato! Conversione impossibile. Installa FFmpeg nel PATH."
    
    # Dialogs
    DIALOG_SELECT_FOLDER = "Seleziona cartella"
    MSG_ERROR_TITLE = "Errore"
    MSG_HISTORY_START = "Download da: {}"

    # NEW KEYS (Translate these keys into your language)
    SETTINGS_COOKIES_GROUP = "Cookies File"
    BTN_SELECT_COOKIES_FILE = "Select .txt file"
    BTN_CLEAR_COOKIES_FILE = "Clear Path"
    COOKIES_FILE_PLACEHOLDER = "Path to cookies file (Netscape format)"
    COOKIES_FILE_FILTER = "Cookies Files (*.txt);;All Files (*.*)"
    SETTINGS_PROXY_GROUP = "Proxy (Socks5/HTTP)"
    PROXY_INPUT_PLACEHOLDER = "Enter proxy URL (e.g., http://user:pass@ip:port)"
