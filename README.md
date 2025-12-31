# Lumi (yt-dlp GUI) 🎵

**Lumi** - a comfortable, simple, and fast audio & video downloader with a beautiful interface and no unnecessary clutter, supporting downloads from 1000+ sites thanks to **yt-dlp**.

---

## ⚡ Features Summary

### 🎬 Audio & Video
- Extract audio to **MP3 - M4A - OPUS - WAV** 
* Download video in various qualities:
    * 🔥 **Best** - Maximum available resolution (e.g., 4K, 1080p).
    * ⚖️ **Medium** - Up to 720p size.
    * 📉 **Worst** - The minimal file size available.

### 🎨 Modern UI / UX
- Fully customizable **Light ☀️** and **Dark 🌙** themes with GIF-based dynamic backgrounds  
- Dynamic animated themes with clockwise motion  
- Clean and minimalistic design with reduced visual clutter

### 🌍 Localization
- Supports **20 languages**
- Switch languages **on the fly** in settings  

### 🌍 Supported Languages

![🇸🇦](https://flagcdn.com/24x18/sa.png) ![🇩🇪](https://flagcdn.com/24x18/de.png) ![🇬🇷](https://flagcdn.com/24x18/gr.png) ![🇬🇧](https://flagcdn.com/24x18/gb.png) ![🇪🇸](https://flagcdn.com/24x18/es.png) ![🇫🇷](https://flagcdn.com/24x18/fr.png) ![🇮🇳](https://flagcdn.com/24x18/in.png) ![🇮🇩](https://flagcdn.com/24x18/id.png) ![🇮🇹](https://flagcdn.com/24x18/it.png) ![🇯🇵](https://flagcdn.com/24x18/jp.png) ![🇰🇷](https://flagcdn.com/24x18/kr.png) ![🇳🇱](https://flagcdn.com/24x18/nl.png) ![🇳🇴](https://flagcdn.com/24x18/no.png) ![🇵🇱](https://flagcdn.com/24x18/pl.png) ![🇵🇹](https://flagcdn.com/24x18/pt.png) ![🇸🇪](https://flagcdn.com/24x18/se.png) ![🇹🇷](https://flagcdn.com/24x18/tr.png) ![🇺🇦](https://flagcdn.com/24x18/ua.png) ![🇻🇳](https://flagcdn.com/24x18/vn.png) ![🇨🇳](https://flagcdn.com/24x18/cn.png)








### 🛡️ Safety & Stability
- **Isolated download folders** (unique temporary folder per process)  
- **Auto-cleanup** of temporary files on completion or error  
- Real-time display of **speed, progress (%)**, and **ETA**  

### ⚡ Other
- Built-in check for **yt-dlp** updates  
- Checking FFMPEG before start 
- Descriptions of actions in logs

---

## 📸 Screenshots
*Light theme interface ☀️*

![Light theme](static/white.png)  

*Dark theme interface 🌙*

![Dark theme](static/dark.png)  

*Settings panel ⚙️*

![Settings](static/options.png)  


---

## 🛠️ Technical Stack

| Component | Technology | Description |
|-----------|-----------|------------|
| Language | Python 3.10+ | Core application logic |
| GUI | PySide6 (Qt) | Modern, responsive interface |
| Core | yt-dlp | Powerful download engine supporting many platforms |
| Media | FFmpeg | Audio/video conversion and extraction |
| Networking | Requests | API calls for update checking |

---


### ⚙️ Customization

- You can add any custom theme: just drop your favorite GIF file into `assets/gifs` and name it according to the theme, e.g., `white.gif` / `black.gif`.
- Add or modify languages in `src/strings`: take one of the existing files, copy it, translate the `String keys =` values for your language, and it will appear in the settings.

---

### 🚀 Installation & Run

**Requirements:**  

- FFmpeg - either install it system-wide, or simply put the `FFmpeg` folder into `\src\ffmpeg`; the program will detect it automatically.  
### Supported:  Windows / macOS / Linux (tested on Windows)

  
## **Installation & Run:**  

### 1. Clone the repository:
```bash
git clone https://github.com/eug0x/lumi-yt-dlp-gui
```
### 2. Install dependencies:
```
pip install -r requirements.txt
```
### 3. Run
```
python main.py
```




