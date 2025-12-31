# \src\utils

from src.utils.system import find_ffmpeg_path

def run_ffmpeg_check_and_log(signals, app_settings):
    s = app_settings.current_language_class
    
    if not find_ffmpeg_path():
        signals.log.emit(s.WARN_FFMPEG_MISSING)