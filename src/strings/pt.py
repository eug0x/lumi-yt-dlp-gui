class Strings:
    
    LANGUAGE_NAME = "Português"
    
    # Placeholders & Labels
    URL_PLACEHOLDER = "Cole o URL do vídeo ou áudio"
    FOLDER_PLACEHOLDER = "Selecione a pasta para salvar"
    STATUS_WAITING = "Aguardando..."
    STATUS_DOWNLOADING = "Baixando..."
    
    STATUS_STOPPED = "Parado"
    STATUS_DONE = "Concluído"
    STATUS_ERROR = "Erro"
    
    QUALITY_BEST = "Melhor"
    QUALITY_MEDIUM = "Média"
    QUALITY_WORST = "Pior"

    STATUS_DOWNLOADING_PROGRESS = "Status: {progress:.1f}% Velocidade: {speed} ETA: {eta}"
    STATUS_PLAYLIST_PROGRESS = "Playlist: vídeo {current} de {total} ({percent:.1f}%)"
    
    LOG_MOVE_SUCCESS = "Arquivo movido com sucesso para: {output_path}"
    LOG_MOVE_ERROR = "Erro ao mover arquivo: {error}"
    LOG_FILE_NOT_FOUND = "Erro: arquivo final não encontrado na pasta temporária."
    LOG_CRITICAL_ERROR = "Erro crítico: {error}"
    LOG_DOWNLOAD_ERROR = "Erro no download yt-dlp" 
    
    # Buttons
    BTN_AUDIO = "Áudio"
    BTN_VIDEO = "Vídeo"
    BTN_START = "Iniciar"
    BTN_STOP = "Parar"
    BTN_CLEAR = "Limpar"
    BTN_THEME = "Tema"

    # Options
    BTN_SETTINGS = "Opções"
    BTN_BACK = "Voltar"            
    SETTINGS_TITLE = "Versão 1.1.0"
    SETTINGS_THEME = "Tema"
    SETTINGS_LANGUAGE = "Idioma"
    SETTINGS_CHECK_UPDATES_GROUP = "Verificar atualizações do yt-dlp"
    SETTINGS_THEME_LIGHT = "Claro"
    SETTINGS_THEME_DARK = "Escuro"
    SETTINGS_UPDATES_ON = "Ativar"
    SETTINGS_UPDATES_OFF = "Desativar"
    MSG_ERROR_NO_DATA = "Selecione pasta + cole URL"

    # Yt_dlp check
    LOG_UPDATE_CHECK_START = "Verificando versão do yt-dlp..."
    LOG_UPDATE_DLP_NOT_FOUND = "Erro: yt-dlp não encontrado no sistema."
    LOG_UPDATE_DLP_NEW_AVAILABLE = "IMPORTANTE: Nova versão do yt-dlp disponível!"
    LOG_UPDATE_DLP_YOUR_VERSION = "Sua"
    LOG_UPDATE_DLP_IS_ACTUAL = "yt-dlp está atualizado. Versão"
    LOG_UPDATE_DLP_VERSION_INSTALLED = "Versão yt-dlp instalada"
    LOG_UPDATE_DLP_LATEST = "Mais recente"
    LOG_UPDATE_CHECK_FAILED_NETWORK = "Aviso: não foi possível conectar ao servidor de atualizações (erro de rede).\n(Ignore e continue)"
    LOG_UPDATE_CHECK_ERROR = "Erro crítico ao verificar versão"

    # ffmpeg check
    WARN_FFMPEG_MISSING = "AVISO: FFmpeg não encontrado! Conversão impossível. Por favor, instale FFmpeg no PATH."
    
    # Dialogs
    DIALOG_SELECT_FOLDER = "Selecionar pasta"
    MSG_ERROR_TITLE = "Erro"
    MSG_HISTORY_START = "Baixando de: {}"

    # NEW KEYS (Translate these keys into your language)
    SETTINGS_COOKIES_GROUP = "Cookies File"
    BTN_SELECT_COOKIES_FILE = "Select .txt file"
    BTN_CLEAR_COOKIES_FILE = "Clear Path"
    COOKIES_FILE_PLACEHOLDER = "Path to cookies file (Netscape format)"
    COOKIES_FILE_FILTER = "Cookies Files (*.txt);;All Files (*.*)"
    SETTINGS_PROXY_GROUP = "Proxy (Socks5/HTTP)"
    PROXY_INPUT_PLACEHOLDER = "Enter proxy URL (e.g., http://user:pass@ip:port)"
