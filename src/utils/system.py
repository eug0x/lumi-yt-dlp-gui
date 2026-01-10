# src/utils/systme.py

import os
import sys
import requests
import time
import shutil
import tempfile
import uuid
import subprocess
from shutil import which

def find_ffmpeg_path():
    if getattr(sys, 'frozen', False):
        base_path = sys._MEIPASS # type: ignore
    else:
        base_path = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        
    ffmpeg_exe_names = ['ffmpeg.exe', 'ffmpeg']
    
    for exe_name in ffmpeg_exe_names:
        full_path = os.path.join(base_path, 'ffmpeg', 'bin', exe_name)
        if os.path.isfile(full_path):
            return full_path

    ffmpeg_in_path = which("ffmpeg")
    if ffmpeg_in_path:
        return ffmpeg_in_path
        
    return None

def get_temp_dir():
    base_temp = tempfile.gettempdir()
    unique_dir_name = f"MusicGui_dl_{uuid.uuid4().hex}"
    temp_path = os.path.join(base_temp, unique_dir_name)
    
    os.makedirs(temp_path, exist_ok=True)
    return temp_path

def cleanup_temp_dir(temp_path):
    if os.path.exists(temp_path):
        try:
            shutil.rmtree(temp_path)
        except OSError:
            pass

def get_installed_yt_dlp_version():
    try:
        result = subprocess.run(
            ['yt-dlp', '--version'], 
            capture_output=True, 
            text=True, 
            check=True,
            timeout=5
        )
        return result.stdout.strip()
    except Exception:
        return None

def version_to_tuple(v):
    return tuple(map(int, v.split('.')))

def check_yt_dlp_update(signals, app_settings):
    ONE_DAY_SECONDS = 60 * 60 * 24
    current_time = int(time.time())
    s = app_settings.current_language_class

    if not app_settings.check_updates:
        return

    if (current_time - app_settings.last_update_check) < ONE_DAY_SECONDS:
        return

    installed_version = get_installed_yt_dlp_version()
    if not installed_version:
        signals.log.emit(s.LOG_UPDATE_DLP_NOT_FOUND)
        return

    try:
        signals.log.emit(s.LOG_UPDATE_CHECK_START)
        r = requests.get("https://api.github.com/repos/yt-dlp/yt-dlp/releases/latest", timeout=5)
        r.raise_for_status()
        latest_version = r.json().get("tag_name", "Unknown")
        if latest_version.startswith('v'):
            latest_version = latest_version[1:]
        
        app_settings.set_last_update_check(current_time)
        
        installed_v_tuple = version_to_tuple(installed_version)
        latest_v_tuple = version_to_tuple(latest_version)

        if latest_v_tuple > installed_v_tuple:
            signals.log.emit(f"{s.LOG_UPDATE_DLP_NEW_AVAILABLE}: {latest_version}. ({s.LOG_UPDATE_DLP_YOUR_VERSION}: {installed_version})")
        elif latest_v_tuple == installed_v_tuple:
            signals.log.emit(f"{s.LOG_UPDATE_DLP_IS_ACTUAL}: {installed_version}")
        else:
            signals.log.emit(f"{s.LOG_UPDATE_DLP_VERSION_INSTALLED}: {installed_version} ({s.LOG_UPDATE_DLP_LATEST}: {latest_version}).")
        
    except requests.exceptions.RequestException:
        signals.log.emit(s.LOG_UPDATE_CHECK_FAILED_NETWORK)
    except Exception as e:
        signals.log.emit(f"{s.LOG_UPDATE_CHECK_ERROR}: {e}")