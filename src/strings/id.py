class Strings:
    
    LANGUAGE_NAME = "Bahasa Indonesia"
    
    # Placeholders & Labels
    URL_PLACEHOLDER = "Tempel URL video atau audio"
    FOLDER_PLACEHOLDER = "Pilih folder untuk menyimpan"
    STATUS_WAITING = "Menunggu..."
    STATUS_DOWNLOADING = "Mengunduh..."
    
    STATUS_STOPPED = "Dihentikan"
    STATUS_DONE = "Selesai"
    STATUS_ERROR = "Kesalahan"
    
    QUALITY_BEST = "Terbaik"
    QUALITY_MEDIUM = "Sedang"
    QUALITY_WORST = "Terburuk"

    STATUS_DOWNLOADING_PROGRESS = "Status: {progress:.1f}% Kecepatan: {speed} ETA: {eta}"
    STATUS_PLAYLIST_PROGRESS = "Playlist: video {current} dari {total} ({percent:.1f}%)"
    
    LOG_MOVE_SUCCESS = "File berhasil dipindahkan ke: {output_path}"
    LOG_MOVE_ERROR = "Kesalahan saat memindahkan file: {error}"
    LOG_FILE_NOT_FOUND = "Kesalahan: File akhir tidak ditemukan di folder sementara."
    LOG_CRITICAL_ERROR = "Kesalahan kritis: {error}"
    LOG_DOWNLOAD_ERROR = "Kesalahan unduh yt-dlp" 
    
    # Buttons
    BTN_AUDIO = "Audio"
    BTN_VIDEO = "Video"
    BTN_START = "Mulai"
    BTN_STOP = "Berhenti"
    BTN_CLEAR = "Bersihkan"
    BTN_THEME = "Tema"

    # Options
    BTN_SETTINGS = "Opsi"
    BTN_BACK = "Kembali"            
    SETTINGS_TITLE = "Versi 1.1.0"
    SETTINGS_THEME = "Tema"
    SETTINGS_LANGUAGE = "Bahasa"
    SETTINGS_CHECK_UPDATES_GROUP = "Periksa pembaruan yt-dlp"
    SETTINGS_THEME_LIGHT = "Terang"
    SETTINGS_THEME_DARK = "Gelap"
    SETTINGS_UPDATES_ON = "Aktifkan"
    SETTINGS_UPDATES_OFF = "Nonaktifkan"
    MSG_ERROR_NO_DATA = "Pilih folder + tempel URL"

    # Yt_dlp check
    LOG_UPDATE_CHECK_START = "Memeriksa versi yt-dlp..."
    LOG_UPDATE_DLP_NOT_FOUND = "Kesalahan: yt-dlp tidak ditemukan di sistem."
    LOG_UPDATE_DLP_NEW_AVAILABLE = "PENTING: Versi yt-dlp baru tersedia!"
    LOG_UPDATE_DLP_YOUR_VERSION = "Versi Anda"
    LOG_UPDATE_DLP_IS_ACTUAL = "yt-dlp sudah terbaru. Versi"
    LOG_UPDATE_DLP_VERSION_INSTALLED = "Versi yt-dlp terinstal"
    LOG_UPDATE_DLP_LATEST = "Terbaru"
    LOG_UPDATE_CHECK_FAILED_NETWORK = "Peringatan: Tidak dapat terhubung ke server pembaruan (kesalahan jaringan).\n(Abaikan dan lanjutkan)"
    LOG_UPDATE_CHECK_ERROR = "Kesalahan kritis saat memeriksa versi"

    # ffmpeg check
    WARN_FFMPEG_MISSING = "PERINGATAN: FFmpeg tidak ditemukan! Konversi tidak mungkin. Silakan instal FFmpeg di PATH."
    
    # Dialogs
    DIALOG_SELECT_FOLDER = "Pilih folder"
    MSG_ERROR_TITLE = "Kesalahan"
    MSG_HISTORY_START = "Mengunduh dari: {}"

    # NEW KEYS (Translate these keys into your language)
    SETTINGS_COOKIES_GROUP = "Cookies File"
    BTN_SELECT_COOKIES_FILE = "Select .txt file"
    BTN_CLEAR_COOKIES_FILE = "Clear Path"
    COOKIES_FILE_PLACEHOLDER = "Path to cookies file (Netscape format)"
    COOKIES_FILE_FILTER = "Cookies Files (*.txt);;All Files (*.*)"
    SETTINGS_PROXY_GROUP = "Proxy (Socks5/HTTP)"
    PROXY_INPUT_PLACEHOLDER = "Enter proxy URL (e.g., http://user:pass@ip:port)"
