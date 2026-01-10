class Strings:
    
    LANGUAGE_NAME = "한국어"
    
    # Placeholders & Labels
    URL_PLACEHOLDER = "비디오 또는 오디오 URL 붙여넣기"
    FOLDER_PLACEHOLDER = "저장할 폴더 선택"
    STATUS_WAITING = "대기 중..."
    STATUS_DOWNLOADING = "다운로드 중..."
    
    STATUS_STOPPED = "중지됨"
    STATUS_DONE = "완료"
    STATUS_ERROR = "오류"
    
    QUALITY_BEST = "최고"
    QUALITY_MEDIUM = "보통"
    QUALITY_WORST = "최악"

    STATUS_DOWNLOADING_PROGRESS = "상태: {progress:.1f}% 속도: {speed} ETA: {eta}"
    STATUS_PLAYLIST_PROGRESS = "재생목록: 비디오 {current} / {total} ({percent:.1f}%)"
    
    LOG_MOVE_SUCCESS = "파일이 성공적으로 이동되었습니다: {output_path}"
    LOG_MOVE_ERROR = "파일 이동 오류: {error}"
    LOG_FILE_NOT_FOUND = "오류: 임시 폴더에 최종 파일이 없습니다."
    LOG_CRITICAL_ERROR = "치명적 오류: {error}"
    LOG_DOWNLOAD_ERROR = "yt-dlp 다운로드 오류" 
    
    # Buttons
    BTN_AUDIO = "오디오"
    BTN_VIDEO = "비디오"
    BTN_START = "시작"
    BTN_STOP = "중지"
    BTN_CLEAR = "삭제"
    BTN_THEME = "테마"

    # Options
    BTN_SETTINGS = "옵션"
    BTN_BACK = "뒤로"            
    SETTINGS_TITLE = "버전 1.1.0"
    SETTINGS_THEME = "테마"
    SETTINGS_LANGUAGE = "언어"
    SETTINGS_CHECK_UPDATES_GROUP = "yt-dlp 업데이트 확인"
    SETTINGS_THEME_LIGHT = "라이트"
    SETTINGS_THEME_DARK = "다크"
    SETTINGS_UPDATES_ON = "활성화"
    SETTINGS_UPDATES_OFF = "비활성화"
    MSG_ERROR_NO_DATA = "폴더 선택 + URL 붙여넣기"

    # Yt_dlp check
    LOG_UPDATE_CHECK_START = "yt-dlp 버전 확인 중..."
    LOG_UPDATE_DLP_NOT_FOUND = "오류: 시스템에서 yt-dlp를 찾을 수 없습니다."
    LOG_UPDATE_DLP_NEW_AVAILABLE = "중요: 새 yt-dlp 버전 사용 가능!"
    LOG_UPDATE_DLP_YOUR_VERSION = "사용자 버전"
    LOG_UPDATE_DLP_IS_ACTUAL = "yt-dlp 최신 버전입니다. 버전"
    LOG_UPDATE_DLP_VERSION_INSTALLED = "설치된 yt-dlp 버전"
    LOG_UPDATE_DLP_LATEST = "최신"
    LOG_UPDATE_CHECK_FAILED_NETWORK = "경고: 업데이트 서버에 연결할 수 없습니다 (네트워크 오류).\n(무시하고 계속 진행)"
    LOG_UPDATE_CHECK_ERROR = "버전 확인 중 치명적 오류"

    # ffmpeg check
    WARN_FFMPEG_MISSING = "경고: FFmpeg를 찾을 수 없습니다! 변환 불가. PATH에 FFmpeg 설치 필요."
    
    # Dialogs
    DIALOG_SELECT_FOLDER = "폴더 선택"
    MSG_ERROR_TITLE = "오류"
    MSG_HISTORY_START = "다운로드 중: {}"

    # NEW KEYS (Translate these keys into your language)
    SETTINGS_COOKIES_GROUP = "Cookies File"
    BTN_SELECT_COOKIES_FILE = "Select .txt file"
    BTN_CLEAR_COOKIES_FILE = "Clear Path"
    COOKIES_FILE_PLACEHOLDER = "Path to cookies file (Netscape format)"
    COOKIES_FILE_FILTER = "Cookies Files (*.txt);;All Files (*.*)"
    SETTINGS_PROXY_GROUP = "Proxy (Socks5/HTTP)"
    PROXY_INPUT_PLACEHOLDER = "Enter proxy URL (e.g., http://user:pass@ip:port)"