class Strings:
    
    LANGUAGE_NAME = "日本語"
    
    # Placeholders & Labels
    URL_PLACEHOLDER = "ビデオまたはオーディオのURLを貼り付け"
    FOLDER_PLACEHOLDER = "保存するフォルダを選択"
    STATUS_WAITING = "待機中..."
    STATUS_DOWNLOADING = "ダウンロード中..."
    
    STATUS_STOPPED = "停止"
    STATUS_DONE = "完了"
    STATUS_ERROR = "エラー"
    
    QUALITY_BEST = "最高"
    QUALITY_MEDIUM = "中"
    QUALITY_WORST = "最低"

    STATUS_DOWNLOADING_PROGRESS = "状態: {progress:.1f}% 速度: {speed} 推定完了: {eta}"
    STATUS_PLAYLIST_PROGRESS = "プレイリスト: ビデオ {current} / {total} ({percent:.1f}%)"
    
    LOG_MOVE_SUCCESS = "ファイルを次の場所に移動しました: {output_path}"
    LOG_MOVE_ERROR = "ファイル移動エラー: {error}"
    LOG_FILE_NOT_FOUND = "エラー: 一時フォルダに最終ファイルが見つかりません。"
    LOG_CRITICAL_ERROR = "重大なエラー: {error}"
    LOG_DOWNLOAD_ERROR = "yt-dlp ダウンロードエラー" 
    
    # Buttons
    BTN_AUDIO = "オーディオ"
    BTN_VIDEO = "ビデオ"
    BTN_START = "開始"
    BTN_STOP = "停止"
    BTN_CLEAR = "クリア"
    BTN_THEME = "テーマ"

    # Options
    BTN_SETTINGS = "オプション"
    BTN_BACK = "戻る"            
    SETTINGS_TITLE = "バージョン 1.1.0"
    SETTINGS_THEME = "テーマ"
    SETTINGS_LANGUAGE = "言語"
    SETTINGS_CHECK_UPDATES_GROUP = "yt-dlp アップデートを確認"
    SETTINGS_THEME_LIGHT = "ライト"
    SETTINGS_THEME_DARK = "ダーク"
    SETTINGS_UPDATES_ON = "有効"
    SETTINGS_UPDATES_OFF = "無効"
    MSG_ERROR_NO_DATA = "フォルダを選択 + URLを貼り付け"

    # Yt_dlp check
    LOG_UPDATE_CHECK_START = "yt-dlp のバージョンを確認中..."
    LOG_UPDATE_DLP_NOT_FOUND = "エラー: システムに yt-dlp が見つかりません。"
    LOG_UPDATE_DLP_NEW_AVAILABLE = "重要: 新しい yt-dlp バージョンが利用可能です！"
    LOG_UPDATE_DLP_YOUR_VERSION = "あなたの"
    LOG_UPDATE_DLP_IS_ACTUAL = "yt-dlp は最新です。バージョン"
    LOG_UPDATE_DLP_VERSION_INSTALLED = "インストール済み yt-dlp バージョン"
    LOG_UPDATE_DLP_LATEST = "最新"
    LOG_UPDATE_CHECK_FAILED_NETWORK = "警告: アップデートサーバーに接続できません（ネットワークエラー）。\n(無視して続行)"
    LOG_UPDATE_CHECK_ERROR = "バージョン確認中の重大なエラー"

    # ffmpeg check
    WARN_FFMPEG_MISSING = "警告: FFmpeg が見つかりません！変換できません。FFmpeg を PATH にインストールしてください。"
    
    # Dialogs
    DIALOG_SELECT_FOLDER = "フォルダを選択"
    MSG_ERROR_TITLE = "エラー"
    MSG_HISTORY_START = "からダウンロード中: {}"

    # NEW KEYS (Translate these keys into your language)
    SETTINGS_COOKIES_GROUP = "Cookies File"
    BTN_SELECT_COOKIES_FILE = "Select .txt file"
    BTN_CLEAR_COOKIES_FILE = "Clear Path"
    COOKIES_FILE_PLACEHOLDER = "Path to cookies file (Netscape format)"
    COOKIES_FILE_FILTER = "Cookies Files (*.txt);;All Files (*.*)"
    SETTINGS_PROXY_GROUP = "Proxy (Socks5/HTTP)"
    PROXY_INPUT_PLACEHOLDER = "Enter proxy URL (e.g., http://user:pass@ip:port)"
