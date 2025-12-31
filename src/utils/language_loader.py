# src/utils/language_loader.py

import os
import importlib.util
from src.strings.en import Strings 

def load_available_languages():
    
    language_list = []
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    strings_dir = os.path.join(current_dir, '..', 'strings')
    
    if not os.path.exists(strings_dir):
        return [Strings]
        
    for filename in os.listdir(strings_dir):
        if filename.endswith('.py') and filename != '__init__.py':
            module_name = filename[:-3]
            file_path = os.path.join(strings_dir, filename)
            try:
                spec = importlib.util.spec_from_file_location(module_name, file_path)
                if spec and spec.loader:
                    module = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(module)
                    if hasattr(module, 'Strings') and hasattr(module.Strings, 'LANGUAGE_NAME'):
                        language_list.append(module.Strings)
            except Exception:

                continue
    
    if not language_list:
        language_list = [Strings]
            
    return language_list

def find_language_class_by_name(language_name: str):
    available_langs = load_available_languages()
    for strings_cls in available_langs:
        if strings_cls.LANGUAGE_NAME == language_name:
            return strings_cls
    return Strings