# Lumi 🎵

Comfortable, simple, and fast audio & video downloader with a beautiful interface and no unnecessary clutter, supporting downloads from 1000+ sites thanks to **yt-dlp**.

---

## ⚡ Features Summary

* **🎬 Audio & Video:** Download videos and extract audio in **MP3, M4A, OPUS, WAV**.

* **🎥 Quality Modes:** **Best (4K/1080p)** · **Medium (720p)** · **Worst (min size)**.

* **🌐 Proxy & Cookies:** Supports **proxy** downloads and **cookies** for restricted content.

* **🎨 Modern UI:** Clean interface with **Light / Dark** themes and animated GIF backgrounds.

* **🌍 Localization:** **20 languages** · English primary · ~**85%** translated.

* **🛡️ Stable & Safe:** Isolated temp folders with auto-cleanup.

* **🧪 System Checks:** Auto-check **yt-dlp** updates and **FFMPEG**.


###  Localization
- ![🇸🇦](https://flagcdn.com/24x18/sa.png) ![🇩🇪](https://flagcdn.com/24x18/de.png) ![🇬🇷](https://flagcdn.com/24x18/gr.png) ![🇬🇧](https://flagcdn.com/24x18/gb.png) ![🇪🇸](https://flagcdn.com/24x18/es.png) ![🇫🇷](https://flagcdn.com/24x18/fr.png) ![🇮🇳](https://flagcdn.com/24x18/in.png) ![🇮🇩](https://flagcdn.com/24x18/id.png) ![🇮🇹](https://flagcdn.com/24x18/it.png) ![🇯🇵](https://flagcdn.com/24x18/jp.png) ![🇰🇷](https://flagcdn.com/24x18/kr.png) ![🇳🇱](https://flagcdn.com/24x18/nl.png) ![🇳🇴](https://flagcdn.com/24x18/no.png) ![🇵🇱](https://flagcdn.com/24x18/pl.png) ![🇵🇹](https://flagcdn.com/24x18/pt.png) ![🇸🇪](https://flagcdn.com/24x18/se.png) ![🇹🇷](https://flagcdn.com/24x18/tr.png) ![🇺🇦](https://flagcdn.com/24x18/ua.png) ![🇻🇳](https://flagcdn.com/24x18/vn.png) ![🇨🇳](https://flagcdn.com/24x18/cn.png)




## 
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
| GUI | PySide6 (Qt) | Interface |
| Core | yt-dlp | Download engine |
| Media | FFmpeg | Audio/video conversion and extraction |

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




