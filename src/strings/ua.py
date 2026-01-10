class Strings:
    
    LANGUAGE_NAME = "Українська"
    
    # Placeholders & Labels
    URL_PLACEHOLDER = "Вставте посилання на відео або аудіо"
    FOLDER_PLACEHOLDER = "Оберіть папку для збереження"
    STATUS_WAITING = "Очікування..."
    STATUS_DOWNLOADING = "Завантаження..."
    
    STATUS_STOPPED = "Зупинено"
    STATUS_DONE = "Готово"
    STATUS_ERROR = "Помилка"
    
    QUALITY_BEST = "Найкраща"
    QUALITY_MEDIUM = "Середня"
    QUALITY_WORST = "Найгірша"

    STATUS_DOWNLOADING_PROGRESS = "Статус: {progress:.1f}% Швидкість: {speed} ETA: {eta}"
    STATUS_PLAYLIST_PROGRESS = "Плейлист: відео {current} з {total} ({percent:.1f}%)"
    
    LOG_MOVE_SUCCESS = "Файл успішно переміщено до: {output_path}"
    LOG_MOVE_ERROR = "Помилка переміщення файлу: {error}"
    LOG_FILE_NOT_FOUND = "Помилка: Фінальний файл не знайдено у тимчасовій папці."
    LOG_CRITICAL_ERROR = "Критична помилка: {error}"
    LOG_DOWNLOAD_ERROR = "Помилка завантаження yt-dlp" 
    
    # Buttons
    BTN_AUDIO = "Аудіо"
    BTN_VIDEO = "Відео"
    BTN_START = "Пуск"
    BTN_STOP = "Стоп"
    BTN_CLEAR = "Стерти"
    BTN_THEME = "Тема"

    # Options
    BTN_SETTINGS = "Опції" 
    BTN_BACK = "Назад"            
    SETTINGS_TITLE = "Версія 1.0.0"
    SETTINGS_THEME = "Тема"
    SETTINGS_LANGUAGE = "Мова"
    SETTINGS_CHECK_UPDATES_GROUP = "Перевірка оновлень yt-dlp"
    SETTINGS_THEME_LIGHT = "Світла"
    SETTINGS_THEME_DARK = "Темна"
    SETTINGS_UPDATES_ON = "Увімкнути"
    SETTINGS_UPDATES_OFF = "Вимкнути"
    MSG_ERROR_NO_DATA = "Оберіть папку для збереження + вставте url"
    SETTINGS_COOKIES_GROUP = "Файл Cookies (для обмеженого контенту)"
    BTN_SELECT_COOKIES_FILE = "Обрати файл *.txt"
    BTN_CLEAR_COOKIES_FILE = "Сбросить путь" 
    COOKIES_FILE_PLACEHOLDER = "Шлях до файлу cookies (Netscape format)"
    COOKIES_FILE_FILTER = "Файли Cookies (*.txt);;Всі файли (*.*)"
    SETTINGS_PROXY_GROUP = "Прокси (Socks5/HTTP)"
    PROXY_INPUT_PLACEHOLDER = "Введіть URL проксі (наприклад, http://user:pass@ip:port)"

    # Yt_dlp check
    LOG_UPDATE_CHECK_START = "Провіряю версію yt-dlp..."
    LOG_UPDATE_DLP_NOT_FOUND = "Помилка: yt-dlp не знайдено в системі."
    LOG_UPDATE_DLP_NEW_AVAILABLE = "ВАЖЛИВО: Доступна нова версія yt-dlp!"
    LOG_UPDATE_DLP_YOUR_VERSION = "Ваша"
    LOG_UPDATE_DLP_IS_ACTUAL = "yt-dlp актуальний. Версія"
    LOG_UPDATE_DLP_VERSION_INSTALLED = "yt-dlp версія встановлена"
    LOG_UPDATE_DLP_LATEST = "Найновіша"
    LOG_UPDATE_CHECK_FAILED_NETWORK = "Увага: Не вдалося підключитися до сервера оновлень (мережева помилка).\n(Не звертайте уваги і продовжуйте роботу)"
    LOG_UPDATE_CHECK_ERROR = "Критична помилка при перевірці версії"

    # ffmpeg check
    WARN_FFMPEG_MISSING = "УВАГА: FFmpeg не знайдено! Конвертація неможлива. Будь ласка, встановіть FFmpeg в PATH."
    
    # Dialogs
    DIALOG_SELECT_FOLDER = "Оберіть папку"
    MSG_ERROR_TITLE = "Помилка"
    MSG_HISTORY_START = "Завантаження з: {}"