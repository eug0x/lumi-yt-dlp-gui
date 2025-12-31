class Strings:
    
    LANGUAGE_NAME = "Türkçe"
    
    # Placeholders & Labels
    URL_PLACEHOLDER = "Video veya ses URL'sini yapıştırın"
    FOLDER_PLACEHOLDER = "Kaydetmek için klasör seçin"
    STATUS_WAITING = "Bekleniyor..."
    STATUS_DOWNLOADING = "İndiriliyor..."
    
    STATUS_STOPPED = "Durduruldu"
    STATUS_DONE = "Tamamlandı"
    STATUS_ERROR = "Hata"
    
    QUALITY_BEST = "En İyi"
    QUALITY_MEDIUM = "Orta"
    QUALITY_WORST = "En Kötü"

    STATUS_DOWNLOADING_PROGRESS = "Durum: {progress:.1f}% Hız: {speed} ETA: {eta}"
    STATUS_PLAYLIST_PROGRESS = "Oynatma Listesi: video {current} / {total} ({percent:.1f}%)"
    
    LOG_MOVE_SUCCESS = "Dosya başarıyla taşındı: {output_path}"
    LOG_MOVE_ERROR = "Dosya taşınırken hata: {error}"
    LOG_FILE_NOT_FOUND = "Hata: Geçici klasörde son dosya bulunamadı."
    LOG_CRITICAL_ERROR = "Kritik hata: {error}"
    LOG_DOWNLOAD_ERROR = "yt-dlp indirme hatası" 
    
    # Buttons
    BTN_AUDIO = "Ses"
    BTN_VIDEO = "Video"
    BTN_START = "Başlat"
    BTN_STOP = "Durdur"
    BTN_CLEAR = "Temizle"
    BTN_THEME = "Tema"

    # Options
    BTN_SETTINGS = "Seçenekler"
    BTN_BACK = "Geri"            
    SETTINGS_TITLE = "Sürüm 1.0.0"
    SETTINGS_THEME = "Tema"
    SETTINGS_LANGUAGE = "Dil"
    SETTINGS_CHECK_UPDATES_GROUP = "yt-dlp güncellemelerini kontrol et"
    SETTINGS_THEME_LIGHT = "Açık"
    SETTINGS_THEME_DARK = "Koyu"
    SETTINGS_UPDATES_ON = "Etkinleştir"
    SETTINGS_UPDATES_OFF = "Devre Dışı"
    MSG_ERROR_NO_DATA = "Klasör seç + URL yapıştır"

    # Yt_dlp check
    LOG_UPDATE_CHECK_START = "yt-dlp sürümü kontrol ediliyor..."
    LOG_UPDATE_DLP_NOT_FOUND = "Hata: Sisteminizde yt-dlp bulunamadı."
    LOG_UPDATE_DLP_NEW_AVAILABLE = "ÖNEMLİ: Yeni yt-dlp sürümü mevcut!"
    LOG_UPDATE_DLP_YOUR_VERSION = "Sizin"
    LOG_UPDATE_DLP_IS_ACTUAL = "yt-dlp güncel. Sürüm"
    LOG_UPDATE_DLP_VERSION_INSTALLED = "Yüklü yt-dlp sürümü"
    LOG_UPDATE_DLP_LATEST = "En Yeni"
    LOG_UPDATE_CHECK_FAILED_NETWORK = "Uyarı: Güncelleme sunucusuna bağlanılamadı (ağ hatası).\n(İhmal edin ve devam edin)"
    LOG_UPDATE_CHECK_ERROR = "Sürüm kontrolü sırasında kritik hata"

    # ffmpeg check
    WARN_FFMPEG_MISSING = "UYARI: FFmpeg bulunamadı! Dönüştürme yapılamaz. Lütfen FFmpeg'i PATH'e kurun."
    
    # Dialogs
    DIALOG_SELECT_FOLDER = "Klasör seç"
    MSG_ERROR_TITLE = "Hata"
    MSG_HISTORY_START = "İndiriliyor: {}"
