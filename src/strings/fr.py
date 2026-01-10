class Strings:
    
    LANGUAGE_NAME = "Français"
    
    # Placeholders & Labels
    URL_PLACEHOLDER = "Collez l'URL de la vidéo ou audio"
    FOLDER_PLACEHOLDER = "Sélectionnez le dossier pour enregistrer"
    STATUS_WAITING = "En attente..."
    STATUS_DOWNLOADING = "Téléchargement..."
    
    STATUS_STOPPED = "Arrêté"
    STATUS_DONE = "Terminé"
    STATUS_ERROR = "Erreur"
    
    QUALITY_BEST = "Meilleur"
    QUALITY_MEDIUM = "Moyen"
    QUALITY_WORST = "Pire"

    STATUS_DOWNLOADING_PROGRESS = "Statut: {progress:.1f}% Vitesse: {speed} ETA: {eta}"
    STATUS_PLAYLIST_PROGRESS = "Playlist: vidéo {current} sur {total} ({percent:.1f}%)"
    
    LOG_MOVE_SUCCESS = "Fichier déplacé avec succès vers : {output_path}"
    LOG_MOVE_ERROR = "Erreur lors du déplacement du fichier : {error}"
    LOG_FILE_NOT_FOUND = "Erreur : Fichier final introuvable dans le dossier temporaire."
    LOG_CRITICAL_ERROR = "Erreur critique : {error}"
    LOG_DOWNLOAD_ERROR = "Erreur de téléchargement yt-dlp" 
    
    # Buttons
    BTN_AUDIO = "Audio"
    BTN_VIDEO = "Vidéo"
    BTN_START = "Démarrer"
    BTN_STOP = "Arrêter"
    BTN_CLEAR = "Effacer"
    BTN_THEME = "Thème"

    # Options
    BTN_SETTINGS = "Options"
    BTN_BACK = "Retour"            
    SETTINGS_TITLE = "Version 1.1.0"
    SETTINGS_THEME = "Thème"
    SETTINGS_LANGUAGE = "Langue"
    SETTINGS_CHECK_UPDATES_GROUP = "Vérifier les mises à jour de yt-dlp"
    SETTINGS_THEME_LIGHT = "Clair"
    SETTINGS_THEME_DARK = "Sombre"
    SETTINGS_UPDATES_ON = "Activer"
    SETTINGS_UPDATES_OFF = "Désactiver"
    MSG_ERROR_NO_DATA = "Sélectionnez un dossier + collez l'URL"

    # Yt_dlp check
    LOG_UPDATE_CHECK_START = "Vérification de la version yt-dlp..."
    LOG_UPDATE_DLP_NOT_FOUND = "Erreur : yt-dlp non trouvé sur le système."
    LOG_UPDATE_DLP_NEW_AVAILABLE = "IMPORTANT : Nouvelle version de yt-dlp disponible !"
    LOG_UPDATE_DLP_YOUR_VERSION = "Votre"
    LOG_UPDATE_DLP_IS_ACTUAL = "yt-dlp est à jour. Version"
    LOG_UPDATE_DLP_VERSION_INSTALLED = "Version yt-dlp installée"
    LOG_UPDATE_DLP_LATEST = "Dernière"
    LOG_UPDATE_CHECK_FAILED_NETWORK = "Attention : Impossible de se connecter au serveur de mise à jour (erreur réseau).\n(Ignorez et continuez)"
    LOG_UPDATE_CHECK_ERROR = "Erreur critique lors de la vérification de la version"

    # ffmpeg check
    WARN_FFMPEG_MISSING = "ATTENTION : FFmpeg non trouvé ! Conversion impossible. Veuillez installer FFmpeg dans PATH."
    
    # Dialogs
    DIALOG_SELECT_FOLDER = "Sélectionner un dossier"
    MSG_ERROR_TITLE = "Erreur"
    MSG_HISTORY_START = "Téléchargement depuis : {}"

    # NEW KEYS (Translate these keys into your language)
    SETTINGS_COOKIES_GROUP = "Cookies File"
    BTN_SELECT_COOKIES_FILE = "Select .txt file"
    BTN_CLEAR_COOKIES_FILE = "Clear Path"
    COOKIES_FILE_PLACEHOLDER = "Path to cookies file (Netscape format)"
    COOKIES_FILE_FILTER = "Cookies Files (*.txt);;All Files (*.*)"
    SETTINGS_PROXY_GROUP = "Proxy (Socks5/HTTP)"
    PROXY_INPUT_PLACEHOLDER = "Enter proxy URL (e.g., http://user:pass@ip:port)"
