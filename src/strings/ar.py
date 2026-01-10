class Strings:
    
    LANGUAGE_NAME = "العربية"
    
    # Placeholders & Labels
    URL_PLACEHOLDER = "الصق رابط الفيديو أو الصوت"
    FOLDER_PLACEHOLDER = "اختر المجلد للحفظ"
    STATUS_WAITING = "جارٍ الانتظار..."
    STATUS_DOWNLOADING = "جارٍ التحميل..."
    
    STATUS_STOPPED = "توقف"
    STATUS_DONE = "تم"
    STATUS_ERROR = "خطأ"
    
    QUALITY_BEST = "الأفضل"
    QUALITY_MEDIUM = "متوسط"
    QUALITY_WORST = "الأسوأ"

    STATUS_DOWNLOADING_PROGRESS = "الحالة: {progress:.1f}% السرعة: {speed} الوقت المتبقي: {eta}"
    STATUS_PLAYLIST_PROGRESS = "قائمة التشغيل: الفيديو {current} من {total} ({percent:.1f}%)"
    
    LOG_MOVE_SUCCESS = "تم نقل الملف بنجاح إلى: {output_path}"
    LOG_MOVE_ERROR = "خطأ عند نقل الملف: {error}"
    LOG_FILE_NOT_FOUND = "خطأ: الملف النهائي غير موجود في المجلد المؤقت."
    LOG_CRITICAL_ERROR = "خطأ فادح: {error}"
    LOG_DOWNLOAD_ERROR = "خطأ في تحميل yt-dlp" 
    
    # Buttons
    BTN_AUDIO = "صوت"
    BTN_VIDEO = "فيديو"
    BTN_START = "بدء"
    BTN_STOP = "إيقاف"
    BTN_CLEAR = "مسح"
    BTN_THEME = "المظهر"

    # Options
    BTN_SETTINGS = "خيارات"
    BTN_BACK = "رجوع"            
    SETTINGS_TITLE = "الإصدار 1.1.0"
    SETTINGS_THEME = "المظهر"
    SETTINGS_LANGUAGE = "اللغة"
    SETTINGS_CHECK_UPDATES_GROUP = "التحقق من تحديثات yt-dlp"
    SETTINGS_THEME_LIGHT = "فاتح"
    SETTINGS_THEME_DARK = "داكن"
    SETTINGS_UPDATES_ON = "تفعيل"
    SETTINGS_UPDATES_OFF = "إيقاف"
    MSG_ERROR_NO_DATA = "اختر المجلد + الصق الرابط"

    # Yt_dlp check
    LOG_UPDATE_CHECK_START = "جارٍ التحقق من إصدار yt-dlp..."
    LOG_UPDATE_DLP_NOT_FOUND = "خطأ: لم يتم العثور على yt-dlp في النظام."
    LOG_UPDATE_DLP_NEW_AVAILABLE = "هام: إصدار جديد من yt-dlp متاح!"
    LOG_UPDATE_DLP_YOUR_VERSION = "إصدارك"
    LOG_UPDATE_DLP_IS_ACTUAL = "yt-dlp محدث. الإصدار"
    LOG_UPDATE_DLP_VERSION_INSTALLED = "الإصدار المثبت من yt-dlp"
    LOG_UPDATE_DLP_LATEST = "الأحدث"
    LOG_UPDATE_CHECK_FAILED_NETWORK = "تنبيه: تعذر الاتصال بخادم التحديثات (خطأ في الشبكة).\n(تجاهل واستمر)"
    LOG_UPDATE_CHECK_ERROR = "خطأ فادح أثناء التحقق من الإصدار"

    # ffmpeg check
    WARN_FFMPEG_MISSING = "تنبيه: لم يتم العثور على FFmpeg! التحويل مستحيل. الرجاء تثبيت FFmpeg في PATH."
    
    # Dialogs
    DIALOG_SELECT_FOLDER = "اختر المجلد"
    MSG_ERROR_TITLE = "خطأ"
    MSG_HISTORY_START = "جارٍ التحميل من: {}"

    # NEW KEYS (Translate these keys into your language)
    SETTINGS_COOKIES_GROUP = "Cookies File"
    BTN_SELECT_COOKIES_FILE = "Select .txt file"
    BTN_CLEAR_COOKIES_FILE = "Clear Path"
    COOKIES_FILE_PLACEHOLDER = "Path to cookies file (Netscape format)"
    COOKIES_FILE_FILTER = "Cookies Files (*.txt);;All Files (*.*)"
    SETTINGS_PROXY_GROUP = "Proxy (Socks5/HTTP)"
    PROXY_INPUT_PLACEHOLDER = "Enter proxy URL (e.g., http://user:pass@ip:port)"
