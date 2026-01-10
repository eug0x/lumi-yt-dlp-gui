class Strings:
    
    LANGUAGE_NAME = "中文"
    
    # Placeholders & Labels
    URL_PLACEHOLDER = "粘贴视频或音频链接"
    FOLDER_PLACEHOLDER = "选择保存文件夹"
    STATUS_WAITING = "等待中..."
    STATUS_DOWNLOADING = "下载中..."
    
    STATUS_STOPPED = "已停止"
    STATUS_DONE = "完成"
    STATUS_ERROR = "错误"
    
    QUALITY_BEST = "最佳"
    QUALITY_MEDIUM = "中等"
    QUALITY_WORST = "最差"

    STATUS_DOWNLOADING_PROGRESS = "状态: {progress:.1f}% 速度: {speed} 预计完成: {eta}"
    STATUS_PLAYLIST_PROGRESS = "播放列表: 视频 {current} / {total} ({percent:.1f}%)"
    
    LOG_MOVE_SUCCESS = "文件已成功移动到: {output_path}"
    LOG_MOVE_ERROR = "移动文件出错: {error}"
    LOG_FILE_NOT_FOUND = "错误: 临时文件夹中未找到最终文件。"
    LOG_CRITICAL_ERROR = "严重错误: {error}"
    LOG_DOWNLOAD_ERROR = "yt-dlp 下载错误" 
    
    # Buttons
    BTN_AUDIO = "音频"
    BTN_VIDEO = "视频"
    BTN_START = "开始"
    BTN_STOP = "停止"
    BTN_CLEAR = "清除"
    BTN_THEME = "主题"

    # Options
    BTN_SETTINGS = "选项"
    BTN_BACK = "返回"            
    SETTINGS_TITLE = "版本 1.1.0"
    SETTINGS_THEME = "主题"
    SETTINGS_LANGUAGE = "语言"
    SETTINGS_CHECK_UPDATES_GROUP = "检查 yt-dlp 更新"
    SETTINGS_THEME_LIGHT = "浅色"
    SETTINGS_THEME_DARK = "深色"
    SETTINGS_UPDATES_ON = "启用"
    SETTINGS_UPDATES_OFF = "禁用"
    MSG_ERROR_NO_DATA = "请选择文件夹 + 粘贴链接"

    # Yt_dlp check
    LOG_UPDATE_CHECK_START = "正在检查 yt-dlp 版本..."
    LOG_UPDATE_DLP_NOT_FOUND = "错误: 系统中未找到 yt-dlp。"
    LOG_UPDATE_DLP_NEW_AVAILABLE = "重要: 有新版本 yt-dlp 可用！"
    LOG_UPDATE_DLP_YOUR_VERSION = "你的版本"
    LOG_UPDATE_DLP_IS_ACTUAL = "yt-dlp 已是最新版本。版本"
    LOG_UPDATE_DLP_VERSION_INSTALLED = "已安装 yt-dlp 版本"
    LOG_UPDATE_DLP_LATEST = "最新版本"
    LOG_UPDATE_CHECK_FAILED_NETWORK = "警告: 无法连接更新服务器（网络错误）。\n(忽略并继续)"
    LOG_UPDATE_CHECK_ERROR = "检查版本时发生严重错误"

    # ffmpeg check
    WARN_FFMPEG_MISSING = "警告: 未找到 FFmpeg！无法转换。请将 FFmpeg 添加到 PATH。"
    
    # Dialogs
    DIALOG_SELECT_FOLDER = "选择文件夹"
    MSG_ERROR_TITLE = "错误"
    MSG_HISTORY_START = "正在下载自: {}"

    # NEW KEYS (Translate these keys into your language)
    SETTINGS_COOKIES_GROUP = "Cookies File"
    BTN_SELECT_COOKIES_FILE = "Select .txt file"
    BTN_CLEAR_COOKIES_FILE = "Clear Path"
    COOKIES_FILE_PLACEHOLDER = "Path to cookies file (Netscape format)"
    COOKIES_FILE_FILTER = "Cookies Files (*.txt);;All Files (*.*)"
    SETTINGS_PROXY_GROUP = "Proxy (Socks5/HTTP)"
    PROXY_INPUT_PLACEHOLDER = "Enter proxy URL (e.g., http://user:pass@ip:port)"
