class Strings:
    
    LANGUAGE_NAME = "Polski"
    
    # Placeholders & Labels
    URL_PLACEHOLDER = "Wklej URL wideo lub audio"
    FOLDER_PLACEHOLDER = "Wybierz folder do zapisania"
    STATUS_WAITING = "Oczekiwanie..."
    STATUS_DOWNLOADING = "Pobieranie..."
    
    STATUS_STOPPED = "Zatrzymano"
    STATUS_DONE = "Gotowe"
    STATUS_ERROR = "Błąd"
    
    QUALITY_BEST = "Najlepsza"
    QUALITY_MEDIUM = "Średnia"
    QUALITY_WORST = "Najgorsza"

    STATUS_DOWNLOADING_PROGRESS = "Status: {progress:.1f}% Prędkość: {speed} ETA: {eta}"
    STATUS_PLAYLIST_PROGRESS = "Playlist: wideo {current} z {total} ({percent:.1f}%)"
    
    LOG_MOVE_SUCCESS = "Plik został pomyślnie przeniesiony do: {output_path}"
    LOG_MOVE_ERROR = "Błąd podczas przenoszenia pliku: {error}"
    LOG_FILE_NOT_FOUND = "Błąd: Plik końcowy nie został znaleziony w folderze tymczasowym."
    LOG_CRITICAL_ERROR = "Błąd krytyczny: {error}"
    LOG_DOWNLOAD_ERROR = "Błąd pobierania yt-dlp" 
    
    # Buttons
    BTN_AUDIO = "Audio"
    BTN_VIDEO = "Wideo"
    BTN_START = "Start"
    BTN_STOP = "Stop"
    BTN_CLEAR = "Wyczyść"
    BTN_THEME = "Motyw"

    # Options
    BTN_SETTINGS = "Opcje"
    BTN_BACK = "Wstecz"            
    SETTINGS_TITLE = "Wersja 1.1.0"
    SETTINGS_THEME = "Motyw"
    SETTINGS_LANGUAGE = "Język"
    SETTINGS_CHECK_UPDATES_GROUP = "Sprawdź aktualizacje yt-dlp"
    SETTINGS_THEME_LIGHT = "Jasny"
    SETTINGS_THEME_DARK = "Ciemny"
    SETTINGS_UPDATES_ON = "Włącz"
    SETTINGS_UPDATES_OFF = "Wyłącz"
    MSG_ERROR_NO_DATA = "Wybierz folder + wklej URL"

    # Yt_dlp check
    LOG_UPDATE_CHECK_START = "Sprawdzanie wersji yt-dlp..."
    LOG_UPDATE_DLP_NOT_FOUND = "Błąd: yt-dlp nie znaleziono w systemie."
    LOG_UPDATE_DLP_NEW_AVAILABLE = "WAŻNE: Nowa wersja yt-dlp dostępna!"
    LOG_UPDATE_DLP_YOUR_VERSION = "Twoja"
    LOG_UPDATE_DLP_IS_ACTUAL = "yt-dlp jest aktualny. Wersja"
    LOG_UPDATE_DLP_VERSION_INSTALLED = "Zainstalowana wersja yt-dlp"
    LOG_UPDATE_DLP_LATEST = "Najnowsza"
    LOG_UPDATE_CHECK_FAILED_NETWORK = "Uwaga: Nie udało się połączyć z serwerem aktualizacji (błąd sieci).\n(Zignoruj i kontynuuj)"
    LOG_UPDATE_CHECK_ERROR = "Krytyczny błąd podczas sprawdzania wersji"

    # ffmpeg check
    WARN_FFMPEG_MISSING = "UWAGA: Nie znaleziono FFmpeg! Konwersja niemożliwa. Zainstaluj FFmpeg w PATH."
    
    # Dialogs
    DIALOG_SELECT_FOLDER = "Wybierz folder"
    MSG_ERROR_TITLE = "Błąd"
    MSG_HISTORY_START = "Pobieranie z: {}"

    # NEW KEYS (Translate these keys into your language)
    SETTINGS_COOKIES_GROUP = "Cookies File"
    BTN_SELECT_COOKIES_FILE = "Select .txt file"
    BTN_CLEAR_COOKIES_FILE = "Clear Path"
    COOKIES_FILE_PLACEHOLDER = "Path to cookies file (Netscape format)"
    COOKIES_FILE_FILTER = "Cookies Files (*.txt);;All Files (*.*)"
    SETTINGS_PROXY_GROUP = "Proxy (Socks5/HTTP)"
    PROXY_INPUT_PLACEHOLDER = "Enter proxy URL (e.g., http://user:pass@ip:port)"
