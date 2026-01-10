# src/core/downloader.py

import subprocess
import os
import re
import glob
import shutil
from src.core.signals import WorkerSignals
from src.utils.system import find_ffmpeg_path, get_temp_dir, cleanup_temp_dir

def build_command(url, temp_folder, format_type, download_playlist, strings_cls, audio_format="mp3", quality="", cookies_file_path="", proxy_url=""):
    ffmpeg_exe_path = find_ffmpeg_path()
    cmd = ["yt-dlp", url, "-P", temp_folder]

    if ffmpeg_exe_path:
        cmd += ["--ffmpeg-location", os.path.dirname(ffmpeg_exe_path)]

    if cookies_file_path and os.path.exists(cookies_file_path):
        cmd += ["--cookies", cookies_file_path]

    if proxy_url:
        cmd += ["--proxy", proxy_url]

    if not download_playlist:
        cmd.append("--no-playlist")
        
    if format_type == "audio":
        cmd += [
            "-x",
            "--audio-format", audio_format,
            "-f", "bestaudio"
        ]
    else:
        if quality == strings_cls.QUALITY_BEST:
            cmd += ["-f", "bestvideo+bestaudio/best"]
        elif quality == strings_cls.QUALITY_MEDIUM:
            cmd += ["-f", "bestvideo[height<=720]+bestaudio/best[height<=720]"]
        else:
            cmd += ["-f", "worst"]
            
    return cmd

def parse_progress(line, signals: WorkerSignals, strings_cls):
    prog_match = re.search(r'\[download\]\s+(\d{1,3}\.\d)%.*?at\s+([\d\.]+\w+/s).*?ETA\s+(\d+:\d+)', line)
    playlist_match = re.search(r'\[download\]\s+Downloading video (\d+) of (\d+)', line)
    
    if prog_match:
        progress = float(prog_match.group(1))
        speed = prog_match.group(2)
        eta = prog_match.group(3)
        
        signals.progress.emit(int(progress)) 
        signals.status.emit(strings_cls.STATUS_DOWNLOADING_PROGRESS.format(progress=progress, speed=speed, eta=eta))

    elif playlist_match:
        current_video = int(playlist_match.group(1))
        total_videos = int(playlist_match.group(2))
        percent = (current_video / total_videos) * 100
        
        signals.progress.emit(int(percent))
        signals.status.emit(strings_cls.STATUS_PLAYLIST_PROGRESS.format(current=current_video, total=total_videos, percent=percent))

def download(url, folder, format_type, download_playlist, signals: WorkerSignals, stop_flag_getter, strings_cls, audio_format="mp3", quality="", cookies_file_path="", proxy_url=""): 
    temp_folder = get_temp_dir()
    download_success = False

    try:
        cmd = build_command(url, temp_folder, format_type, download_playlist, strings_cls, audio_format, quality, cookies_file_path, proxy_url) 
        signals.log.emit(f"Command for yt-dlp: {' '.join(cmd)}")

        creationflags = subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0
        process = subprocess.Popen(
            cmd, 
            stdout=subprocess.PIPE, 
            stderr=subprocess.STDOUT,
            text=True, 
            bufsize=1, 
            universal_newlines=True, 
            creationflags=creationflags
        )

        if process.stdout is not None: 
            for line in process.stdout:
                if stop_flag_getter():
                    process.kill()
                    signals.status.emit(strings_cls.STATUS_STOPPED)
                    break
                
                signals.log.emit(line.strip())
                parse_progress(line, signals, strings_cls)
        else:
            signals.log.emit(strings_cls.LOG_CRITICAL_ERROR.format(error="Process failed to start or stdout is unavailable."))
            signals.finished.emit(False)
            cleanup_temp_dir(temp_folder)
            return
            
        process.wait()
        
        if process.returncode == 0 and not stop_flag_getter():
            signals.progress.emit(100)
            download_success = True
            
        if download_success:
            target_ext = audio_format if format_type == "audio" else "mp4"
            downloaded_files = glob.glob(os.path.join(temp_folder, f"*.{target_ext}"))
            
            if not downloaded_files:
                 downloaded_files = glob.glob(os.path.join(temp_folder, '*'))

            if downloaded_files:
                input_path = downloaded_files[0]
                
                base_name = os.path.splitext(os.path.basename(input_path))[0]
                output_path = os.path.join(folder, f"{base_name}.{target_ext}")
                
                try:
                    shutil.move(input_path, output_path)
                    signals.log.emit(strings_cls.LOG_MOVE_SUCCESS.format(output_path=output_path))
                    signals.status.emit(strings_cls.STATUS_DONE)
                    signals.finished.emit(True)
                except Exception as e:
                    signals.log.emit(strings_cls.LOG_MOVE_ERROR.format(error=e))
                    signals.status.emit(strings_cls.STATUS_ERROR)
                    signals.finished.emit(False)
            else:
                signals.log.emit(strings_cls.LOG_FILE_NOT_FOUND)
                signals.status.emit(strings_cls.STATUS_ERROR)
                signals.finished.emit(False)

        elif stop_flag_getter():
            signals.finished.emit(False)
        else:
            signals.log.emit(strings_cls.LOG_DOWNLOAD_ERROR)
            signals.status.emit(strings_cls.STATUS_ERROR)
            signals.finished.emit(False)
            
    except Exception as e:
        signals.log.emit(strings_cls.LOG_CRITICAL_ERROR.format(error=e))
        signals.status.emit(strings_cls.STATUS_ERROR)
        signals.finished.emit(False)
    finally:
        cleanup_temp_dir(temp_folder)