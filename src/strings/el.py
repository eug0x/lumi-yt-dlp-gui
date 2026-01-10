class Strings:
    
    LANGUAGE_NAME = "Ελληνικά"
    
    # Placeholders & Labels
    URL_PLACEHOLDER = "Επικόλλησε το URL βίντεο ή ήχου"
    FOLDER_PLACEHOLDER = "Επιλέξτε φάκελο για αποθήκευση"
    STATUS_WAITING = "Αναμονή..."
    STATUS_DOWNLOADING = "Λήψη..."
    
    STATUS_STOPPED = "Σταμάτησε"
    STATUS_DONE = "Ολοκληρώθηκε"
    STATUS_ERROR = "Σφάλμα"
    
    QUALITY_BEST = "Καλύτερη"
    QUALITY_MEDIUM = "Μέση"
    QUALITY_WORST = "Χειρότερη"

    STATUS_DOWNLOADING_PROGRESS = "Κατάσταση: {progress:.1f}% Ταχύτητα: {speed} ETA: {eta}"
    STATUS_PLAYLIST_PROGRESS = "Playlist: βίντεο {current} από {total} ({percent:.1f}%)"
    
    LOG_MOVE_SUCCESS = "Το αρχείο μεταφέρθηκε επιτυχώς σε: {output_path}"
    LOG_MOVE_ERROR = "Σφάλμα μετακίνησης αρχείου: {error}"
    LOG_FILE_NOT_FOUND = "Σφάλμα: Το τελικό αρχείο δεν βρέθηκε στον προσωρινό φάκελο."
    LOG_CRITICAL_ERROR = "Κρίσιμο σφάλμα: {error}"
    LOG_DOWNLOAD_ERROR = "Σφάλμα λήψης yt-dlp" 
    
    # Buttons
    BTN_AUDIO = "Ήχος"
    BTN_VIDEO = "Βίντεο"
    BTN_START = "Έναρξη"
    BTN_STOP = "Διακοπή"
    BTN_CLEAR = "Καθαρισμός"
    BTN_THEME = "Θέμα"

    # Options
    BTN_SETTINGS = "Επιλογές"
    BTN_BACK = "Πίσω"            
    SETTINGS_TITLE = "Έκδοση 1.1.0"
    SETTINGS_THEME = "Θέμα"
    SETTINGS_LANGUAGE = "Γλώσσα"
    SETTINGS_CHECK_UPDATES_GROUP = "Έλεγχος ενημερώσεων yt-dlp"
    SETTINGS_THEME_LIGHT = "Φωτεινό"
    SETTINGS_THEME_DARK = "Σκούρο"
    SETTINGS_UPDATES_ON = "Ενεργό"
    SETTINGS_UPDATES_OFF = "Ανενεργό"
    MSG_ERROR_NO_DATA = "Επιλέξτε φάκελο + επικολλήστε URL"

    # Yt_dlp check
    LOG_UPDATE_CHECK_START = "Έλεγχος έκδοσης yt-dlp..."
    LOG_UPDATE_DLP_NOT_FOUND = "Σφάλμα: δεν βρέθηκε yt-dlp στο σύστημα."
    LOG_UPDATE_DLP_NEW_AVAILABLE = "ΣΗΜΑΝΤΙΚΟ: Διαθέσιμη νέα έκδοση yt-dlp!"
    LOG_UPDATE_DLP_YOUR_VERSION = "Η δική σας"
    LOG_UPDATE_DLP_IS_ACTUAL = "yt-dlp είναι ενημερωμένο. Έκδοση"
    LOG_UPDATE_DLP_VERSION_INSTALLED = "Εγκατεστημένη έκδοση yt-dlp"
    LOG_UPDATE_DLP_LATEST = "Νεότερη"
    LOG_UPDATE_CHECK_FAILED_NETWORK = "Προειδοποίηση: Αποτυχία σύνδεσης με διακομιστή ενημερώσεων (σφάλμα δικτύου).\n(Παραβλέψτε και συνεχίστε)"
    LOG_UPDATE_CHECK_ERROR = "Κρίσιμο σφάλμα κατά τον έλεγχο έκδοσης"

    # ffmpeg check
    WARN_FFMPEG_MISSING = "ΠΡΟΕΙΔΟΠΟΙΗΣΗ: Δεν βρέθηκε FFmpeg! Η μετατροπή δεν είναι δυνατή. Εγκαταστήστε το FFmpeg στο PATH."
    
    # Dialogs
    DIALOG_SELECT_FOLDER = "Επιλέξτε φάκελο"
    MSG_ERROR_TITLE = "Σφάλμα"
    MSG_HISTORY_START = "Λήψη από: {}"

    # NEW KEYS (Translate these keys into your language)
    SETTINGS_COOKIES_GROUP = "Cookies File"
    BTN_SELECT_COOKIES_FILE = "Select .txt file"
    BTN_CLEAR_COOKIES_FILE = "Clear Path"
    COOKIES_FILE_PLACEHOLDER = "Path to cookies file (Netscape format)"
    COOKIES_FILE_FILTER = "Cookies Files (*.txt);;All Files (*.*)"
    SETTINGS_PROXY_GROUP = "Proxy (Socks5/HTTP)"
    PROXY_INPUT_PLACEHOLDER = "Enter proxy URL (e.g., http://user:pass@ip:port)"
