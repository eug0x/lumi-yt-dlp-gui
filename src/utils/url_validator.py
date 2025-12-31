# src/utils/url_validator.py

import re

def is_playlist_url(url: str) -> bool:
    return "playlist?list=" in url

def clean_url(url: str) -> str:
    if not is_playlist_url(url):
        url = re.sub(r'([?&])(list|t|index|feature)=[^&]+(&)?', lambda m: '?' if m.group(3) else '', url)
        url = re.sub(r'[?&]$', '', url)
    return url