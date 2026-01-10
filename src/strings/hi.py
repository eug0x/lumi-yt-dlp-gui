class Strings:
    
    LANGUAGE_NAME = "हिन्दी"
    
    # Placeholders & Labels
    URL_PLACEHOLDER = "वीडियो या ऑडियो URL पेस्ट करें"
    FOLDER_PLACEHOLDER = "सहेजने के लिए फ़ोल्डर चुनें"
    STATUS_WAITING = "प्रतीक्षा..."
    STATUS_DOWNLOADING = "डाउनलोड हो रहा है..."
    
    STATUS_STOPPED = "रुका हुआ"
    STATUS_DONE = "संपन्न"
    STATUS_ERROR = "त्रुटि"
    
    QUALITY_BEST = "सर्वोत्तम"
    QUALITY_MEDIUM = "मध्यम"
    QUALITY_WORST = "सबसे खराब"

    STATUS_DOWNLOADING_PROGRESS = "स्थिति: {progress:.1f}% गति: {speed} ETA: {eta}"
    STATUS_PLAYLIST_PROGRESS = "प्ले लिस्ट: वीडियो {current} में से {total} ({percent:.1f}%)"
    
    LOG_MOVE_SUCCESS = "फ़ाइल सफलतापूर्वक स्थानांतरित की गई: {output_path}"
    LOG_MOVE_ERROR = "फ़ाइल स्थानांतरित करने में त्रुटि: {error}"
    LOG_FILE_NOT_FOUND = "त्रुटि: अस्थायी फ़ोल्डर में अंतिम फ़ाइल नहीं मिली।"
    LOG_CRITICAL_ERROR = "गंभीर त्रुटि: {error}"
    LOG_DOWNLOAD_ERROR = "yt-dlp डाउनलोड त्रुटि" 
    
    # Buttons
    BTN_AUDIO = "ऑडियो"
    BTN_VIDEO = "वीडियो"
    BTN_START = "प्रारंभ"
    BTN_STOP = "रोकें"
    BTN_CLEAR = "साफ़ करें"
    BTN_THEME = "थीम"

    # Options
    BTN_SETTINGS = "विकल्प"
    BTN_BACK = "वापस"            
    SETTINGS_TITLE = "संस्करण 1.1.0"
    SETTINGS_THEME = "थीम"
    SETTINGS_LANGUAGE = "भाषा"
    SETTINGS_CHECK_UPDATES_GROUP = "yt-dlp अपडेट जांचें"
    SETTINGS_THEME_LIGHT = "हल्का"
    SETTINGS_THEME_DARK = "गहरा"
    SETTINGS_UPDATES_ON = "सक्रिय करें"
    SETTINGS_UPDATES_OFF = "निष्क्रिय करें"
    MSG_ERROR_NO_DATA = "फ़ोल्डर चुनें + URL पेस्ट करें"

    # Yt_dlp check
    LOG_UPDATE_CHECK_START = "yt-dlp संस्करण जांच रहा है..."
    LOG_UPDATE_DLP_NOT_FOUND = "त्रुटि: सिस्टम में yt-dlp नहीं मिला।"
    LOG_UPDATE_DLP_NEW_AVAILABLE = "महत्वपूर्ण: नया yt-dlp संस्करण उपलब्ध!"
    LOG_UPDATE_DLP_YOUR_VERSION = "आपका"
    LOG_UPDATE_DLP_IS_ACTUAL = "yt-dlp अद्यतन है। संस्करण"
    LOG_UPDATE_DLP_VERSION_INSTALLED = "स्थापित yt-dlp संस्करण"
    LOG_UPDATE_DLP_LATEST = "नवीनतम"
    LOG_UPDATE_CHECK_FAILED_NETWORK = "चेतावनी: अपडेट सर्वर से कनेक्ट नहीं हो सका (नेटवर्क त्रुटि)।\n(उपेक्षा करें और जारी रखें)"
    LOG_UPDATE_CHECK_ERROR = "संस्करण जांचते समय गंभीर त्रुटि"

    # ffmpeg check
    WARN_FFMPEG_MISSING = "चेतावनी: FFmpeg नहीं मिला! रूपांतरण असंभव। कृपया FFmpeg PATH में स्थापित करें।"
    
    # Dialogs
    DIALOG_SELECT_FOLDER = "फ़ोल्डर चुनें"
    MSG_ERROR_TITLE = "त्रुटि"
    MSG_HISTORY_START = "डाउनलोड हो रहा है: {}"

    # NEW KEYS (Translate these keys into your language)
    SETTINGS_COOKIES_GROUP = "Cookies File"
    BTN_SELECT_COOKIES_FILE = "Select .txt file"
    BTN_CLEAR_COOKIES_FILE = "Clear Path"
    COOKIES_FILE_PLACEHOLDER = "Path to cookies file (Netscape format)"
    COOKIES_FILE_FILTER = "Cookies Files (*.txt);;All Files (*.*)"
    SETTINGS_PROXY_GROUP = "Proxy (Socks5/HTTP)"
    PROXY_INPUT_PLACEHOLDER = "Enter proxy URL (e.g., http://user:pass@ip:port)"
