class Strings:
    
    LANGUAGE_NAME = "Tiếng Việt"
    
    # Placeholders & Labels
    URL_PLACEHOLDER = "Dán URL video hoặc âm thanh"
    FOLDER_PLACEHOLDER = "Chọn thư mục để lưu"
    STATUS_WAITING = "Đang chờ..."
    STATUS_DOWNLOADING = "Đang tải..."
    
    STATUS_STOPPED = "Đã dừng"
    STATUS_DONE = "Hoàn thành"
    STATUS_ERROR = "Lỗi"
    
    QUALITY_BEST = "Tốt nhất"
    QUALITY_MEDIUM = "Trung bình"
    QUALITY_WORST = "Tệ nhất"

    STATUS_DOWNLOADING_PROGRESS = "Trạng thái: {progress:.1f}% Tốc độ: {speed} ETA: {eta}"
    STATUS_PLAYLIST_PROGRESS = "Danh sách phát: video {current} / {total} ({percent:.1f}%)"
    
    LOG_MOVE_SUCCESS = "Tệp đã được di chuyển thành công tới: {output_path}"
    LOG_MOVE_ERROR = "Lỗi khi di chuyển tệp: {error}"
    LOG_FILE_NOT_FOUND = "Lỗi: Tệp cuối cùng không tìm thấy trong thư mục tạm."
    LOG_CRITICAL_ERROR = "Lỗi nghiêm trọng: {error}"
    LOG_DOWNLOAD_ERROR = "Lỗi tải yt-dlp" 
    
    # Buttons
    BTN_AUDIO = "Âm thanh"
    BTN_VIDEO = "Video"
    BTN_START = "Bắt đầu"
    BTN_STOP = "Dừng"
    BTN_CLEAR = "Xóa"
    BTN_THEME = "Chủ đề"

    # Options
    BTN_SETTINGS = "Tùy chọn"
    BTN_BACK = "Quay lại"            
    SETTINGS_TITLE = "Phiên bản 1.1.0"
    SETTINGS_THEME = "Chủ đề"
    SETTINGS_LANGUAGE = "Ngôn ngữ"
    SETTINGS_CHECK_UPDATES_GROUP = "Kiểm tra cập nhật yt-dlp"
    SETTINGS_THEME_LIGHT = "Sáng"
    SETTINGS_THEME_DARK = "Tối"
    SETTINGS_UPDATES_ON = "Bật"
    SETTINGS_UPDATES_OFF = "Tắt"
    MSG_ERROR_NO_DATA = "Chọn thư mục + dán URL"

    # Yt_dlp check
    LOG_UPDATE_CHECK_START = "Đang kiểm tra phiên bản yt-dlp..."
    LOG_UPDATE_DLP_NOT_FOUND = "Lỗi: Không tìm thấy yt-dlp trong hệ thống."
    LOG_UPDATE_DLP_NEW_AVAILABLE = "QUAN TRỌNG: Phiên bản yt-dlp mới có sẵn!"
    LOG_UPDATE_DLP_YOUR_VERSION = "Phiên bản của bạn"
    LOG_UPDATE_DLP_IS_ACTUAL = "yt-dlp là phiên bản mới nhất. Phiên bản"
    LOG_UPDATE_DLP_VERSION_INSTALLED = "Phiên bản yt-dlp đã cài đặt"
    LOG_UPDATE_DLP_LATEST = "Mới nhất"
    LOG_UPDATE_CHECK_FAILED_NETWORK = "Cảnh báo: Không thể kết nối máy chủ cập nhật (lỗi mạng).\n(Bỏ qua và tiếp tục)"
    LOG_UPDATE_CHECK_ERROR = "Lỗi nghiêm trọng khi kiểm tra phiên bản"

    # ffmpeg check
    WARN_FFMPEG_MISSING = "CẢNH BÁO: Không tìm thấy FFmpeg! Không thể chuyển đổi. Vui lòng cài FFmpeg vào PATH."
    
    # Dialogs
    DIALOG_SELECT_FOLDER = "Chọn thư mục"
    MSG_ERROR_TITLE = "Lỗi"
    MSG_HISTORY_START = "Đang tải từ: {}"

    # NEW KEYS (Translate these keys into your language)
    SETTINGS_COOKIES_GROUP = "Cookies File"
    BTN_SELECT_COOKIES_FILE = "Select .txt file"
    BTN_CLEAR_COOKIES_FILE = "Clear Path"
    COOKIES_FILE_PLACEHOLDER = "Path to cookies file (Netscape format)"
    COOKIES_FILE_FILTER = "Cookies Files (*.txt);;All Files (*.*)"
    SETTINGS_PROXY_GROUP = "Proxy (Socks5/HTTP)"
    PROXY_INPUT_PLACEHOLDER = "Enter proxy URL (e.g., http://user:pass@ip:port)"
