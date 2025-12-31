class Strings:
    
    LANGUAGE_NAME = "English"
    
    # Placeholders & Labels
    URL_PLACEHOLDER = "Paste video or audio URL"
    FOLDER_PLACEHOLDER = "Select folder to save"
    STATUS_WAITING = "Waiting..."
    STATUS_DOWNLOADING = "Downloading..."
    
    STATUS_STOPPED = "Stopped"
    STATUS_DONE = "Done"
    STATUS_ERROR = "Error"
    
    QUALITY_BEST = "Best"
    QUALITY_MEDIUM = "Medium"
    QUALITY_WORST = "Worst"

    STATUS_DOWNLOADING_PROGRESS = "Status: {progress:.1f}% Speed: {speed} ETA: {eta}"
    STATUS_PLAYLIST_PROGRESS = "Playlist: video {current} of {total} ({percent:.1f}%)"
    
    LOG_MOVE_SUCCESS = "File successfully moved to: {output_path}"
    LOG_MOVE_ERROR = "Error moving file: {error}"
    LOG_FILE_NOT_FOUND = "Error: Final file not found in temporary folder."
    LOG_CRITICAL_ERROR = "Critical error: {error}"
    LOG_DOWNLOAD_ERROR = "yt-dlp download error" 
    
    # Buttons
    BTN_AUDIO = "Audio"
    BTN_VIDEO = "Video"
    BTN_START = "Start"
    BTN_STOP = "Stop"
    BTN_CLEAR = "Clear"
    BTN_THEME = "Theme"

    # Options
    BTN_SETTINGS = "Options"
    BTN_BACK = "Back"            
    SETTINGS_TITLE = "Version 1.0.0"
    SETTINGS_THEME = "Theme"
    SETTINGS_LANGUAGE = "Language"
    SETTINGS_CHECK_UPDATES_GROUP = "Check yt-dlp updates"
    SETTINGS_THEME_LIGHT = "Light"
    SETTINGS_THEME_DARK = "Dark"
    SETTINGS_UPDATES_ON = "Enable"
    SETTINGS_UPDATES_OFF = "Disable"
    MSG_ERROR_NO_DATA = "Select folder + paste URL"

    # Yt_dlp check
    LOG_UPDATE_CHECK_START = "Checking yt-dlp version..."
    LOG_UPDATE_DLP_NOT_FOUND = "Error: yt-dlp not found on system."
    LOG_UPDATE_DLP_NEW_AVAILABLE = "IMPORTANT: New yt-dlp version available!"
    LOG_UPDATE_DLP_YOUR_VERSION = "Your"
    LOG_UPDATE_DLP_IS_ACTUAL = "yt-dlp is up-to-date. Version"
    LOG_UPDATE_DLP_VERSION_INSTALLED = "yt-dlp version installed"
    LOG_UPDATE_DLP_LATEST = "Latest"
    LOG_UPDATE_CHECK_FAILED_NETWORK = "Warning: Could not connect to update server (network error).\n(Ignore and continue)"
    LOG_UPDATE_CHECK_ERROR = "Critical error checking version"

    # ffmpeg check
    WARN_FFMPEG_MISSING = "WARNING: FFmpeg not found! Conversion impossible. Please install FFmpeg in PATH."
    
    # Dialogs
    DIALOG_SELECT_FOLDER = "Select folder"
    MSG_ERROR_TITLE = "Error"
    MSG_HISTORY_START = "Downloading from: {}"
