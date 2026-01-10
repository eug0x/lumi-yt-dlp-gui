# src/gui/style/theme_manager.py

class AppStyle:
    @staticmethod
    def get_scrollbar_style(is_light):
        handle_bg = "#aaa" if is_light else "#777"
        handle_hover = "#777" if is_light else "#aaa"
        trough_bg = "rgba(0, 0, 0, 0.05)" if is_light else "rgba(255, 255, 255, 0.05)"
        
        return f"""
            QScrollBar:vertical, QScrollBar:horizontal {{
                border: none;
                background: {trough_bg};
                width: 6px;  
                margin: 0px 0px 0px 0px;
                border-radius: 3px;  
            }}
            QScrollBar::handle:vertical, QScrollBar::handle:horizontal {{
                background: {handle_bg};
                min-height: 20px;
                border-radius: 3px;  
            }}
            QScrollBar::handle:vertical:hover, QScrollBar::handle:horizontal:hover {{
                background: {handle_hover};
            }}
            QScrollBar::add-line:vertical, QScrollBar::sub-line:vertical,
            QScrollBar::add-line:horizontal, QScrollBar::sub-line:horizontal {{
                border: none;
                background: none;
            }}
        """

    @staticmethod
    def get_menu_style(is_light):
        bg = "rgba(255, 255, 255, 0.95)" if is_light else "rgba(40, 40, 40, 0.95)"
        text_color = "black" if is_light else "white"
        selection_bg = "#eee" if is_light else "#555"
        
        return f"""
            QMenu {{
                background-color: {bg};
                border: 1px solid #777;
                border-radius: 8px;
                color: {text_color};
                padding: 5px;
            }}
            QMenu::item {{
                padding: 5px 15px 5px 15px;
                border-radius: 4px;
            }}
            QMenu::item:selected {{
                background-color: {selection_bg};
            }}
            QMenu::separator {{
                height: 1px;
                background: #bbb;
                margin: 5px 10px;
            }}
        """

    @staticmethod
    def get_combobox_dropdown_style(is_light):
        bg = "rgba(255, 255, 255, 0.95)" if is_light else "rgba(40, 40, 40, 0.95)"
        text_color = "black" if is_light else "white"
        selection_bg = "#eee" if is_light else "#555"
        
        return f"""
            QComboBox QAbstractItemView {{
                background-color: {bg};
                border: none;
                border-radius: 8px;
                color: {text_color};
                selection-background-color: {selection_bg};
                selection-color: {text_color};
                padding: 5px;
            }}
        """

    @staticmethod
    def get_main_button(is_light):
        border_color = "#bbb" if is_light else "#555"
        if is_light:
            return f"""
                QPushButton {{
                    background-color: rgba(255, 255, 255, 0.9);
                    border: 1px solid {border_color};
                    border-radius: 18px;
                    color: black;
                    font-weight: 600;
                }}
                QPushButton:hover {{ background-color: #eee; }}
                QPushButton:checked {{ background-color: #aaa; }}
                QPushButton:focus {{ border: 1px solid {border_color}; outline: none; }}
            """
        else:
            return f"""
                QPushButton {{
                    background-color: rgba(30, 30, 30, 0.7);
                    border: 1px solid {border_color};
                    border-radius: 18px;
                    color: white;
                    font-weight: 600;
                }}
                QPushButton:hover {{ background-color: #444; }}
                QPushButton:checked {{ background-color: white; color: black; }}
                QPushButton:focus {{ border: 1px solid {border_color}; outline: none; }}
            """

    @staticmethod
    def get_toggle_button(is_light):
        border_color = "#bbb" if is_light else "#666" 
        if is_light:
            return f"""
                QPushButton {{
                    background-color: rgba(255, 255, 255, 0.85);
                    border: 1px solid {border_color};
                    border-radius: 18px;
                    padding: 8px 20px;
                    color: black;
                    font-weight: 600;
                    font-size: 14px;
                }}
                QPushButton:hover {{ background-color: #ddd; }}
                QPushButton:checked {{ background-color: #aaa; }}
                QPushButton:focus {{ border: 1px solid {border_color}; outline: none; }}
            """
        else:
            return f"""
                QPushButton {{
                    background-color: rgba(40, 40, 40, 0.8);
                    border: 1px solid {border_color};
                    border-radius: 18px;
                    padding: 8px 20px;
                    color: white;
                    font-weight: 600;
                    font-size: 14px;
                }}
                QPushButton:hover {{ background-color: #555; }}
                QPushButton:checked {{ background-color: #fff; color: black; }}
                QPushButton:focus {{ border: 1px solid {border_color}; outline: none; }}
            """

    @staticmethod
    def get_input_style(is_light):
        bg = "rgba(255, 255, 255, 0.85)" if is_light else "rgba(30, 30, 30, 0.7)"
        border = "#bbb" if is_light else "#555"
        text_color = "black" if is_light else "white"
        return f"""
            QLineEdit, QComboBox, QTextEdit {{
                background-color: {bg};
                border: 1px solid {border};
                border-radius: 14px;
                padding: 10px;
                color: {text_color};
                font-weight: 600;
                font-size: 14px;
            }}
        """

    @staticmethod
    def get_folder_btn_style(is_light):
        bg = "rgba(255, 255, 255, 0.9)" if is_light else "rgba(30, 30, 30, 0.7)"
        border = "#ccc" if is_light else "#555"
        text_color = "black" if is_light else "white"
        hover = "#eee" if is_light else "#444"
        
        focus_border = border 
        
        return f"""
            QPushButton {{
                background-color: {bg};
                border: 1px solid {border};
                border-radius: 14px;
                padding: 0px;
                color: {text_color};
                font-weight: 600;
                font-size: 22px;
            }}
            QPushButton:hover {{ background-color: {hover}; }}
            QPushButton:focus {{ border: 1px solid {focus_border}; outline: none; }}
        """

    @staticmethod
    def get_progress_style(is_light):
        if is_light:
            return """
                QProgressBar {
                    background-color: rgba(220, 220, 220, 0.8);
                    border-radius: 12px;
                    color: #666;
                    text-align: center;
                }
                QProgressBar::chunk {
                    color: #666;
                    border-radius: 12px;
                }
            """
        else:
            return """
                QProgressBar {
                    background-color: rgba(50, 50, 50, 0.6);
                    border-radius: 12px;
                    color: white;
                    text-align: center;
                }
                QProgressBar::chunk {
                    background-color: rgba(255, 255, 255, 0.7);
                    border-radius: 12px;
                }
            """

    @staticmethod
    def get_settings_style(is_light):
        text_color = "#222" if is_light else "#ddd"
        border_color = "#ccc" if is_light else "#555"
        
        bg_color = "rgba(255, 255, 255, 0.95)" if is_light else "rgba(20, 20, 20, 0.85)"
        input_border = "#bbb" if is_light else "#555"
        input_hover = "#eee" if is_light else "#444"
        
        # Стиль QGroupBox удален отсюда (устанавливается в Python в settings_window.py)
        
        scrollbar_style = AppStyle.get_scrollbar_style(is_light)
        # Переиспользование стиля скроллбара для QComboBox QAbstractItemView
        styled_scrollbar = scrollbar_style.replace("QScrollBar:vertical", "QComboBox QAbstractItemView QScrollBar:vertical")
        styled_scrollbar = styled_scrollbar.replace("QScrollBar:horizontal", "QComboBox QAbstractItemView QScrollBar:horizontal")

        return f"""
            QWidget#SettingsWindowContainer {{ 
                color: {text_color};
                background-color: {bg_color}; 
                border-radius: 20px; 
            }}
            
            QPushButton {{
                border: 1px solid {input_border};
                border-radius: 17px;
                color: {text_color};
                padding: 5px 10px;
            }}
            QPushButton:hover {{
                background-color: {input_hover};
            }}
            QPushButton:focus {{
                border: 1px solid {input_border};
                outline: none;
            }}

            QLabel {{
                background-color: transparent;
                color: {text_color};
            }}
            
            QRadioButton {{
                background-color: transparent;
                spacing: 10px;
                padding: 5px 0;
            }}
            
            QComboBox {{
                border: 1px solid {input_border};
                border-radius: 12px;
                color: {text_color};
                padding: 5px 10px 5px 10px; 
            }}
            
            QComboBox::drop-down {{
                border: none;
                background-color: transparent;
            }}
            
            QComboBox QAbstractItemView {{
                /* Фон для выпадающего списка QComboBox */
                background-color: {'rgba(255, 255, 255, 0.7)' if is_light else 'rgba(30, 30, 30, 0.7)'}; 
                border: none;
                border-radius: 8px;
                selection-background-color: {input_hover};
                selection-color: {text_color};
                padding: 1px;
            }}
            
            QLineEdit {{
                border: 1px solid {input_border};
                border-radius: 12px;
                color: {text_color};
                padding: 5px 10px;
            }}

            QScrollArea {{
                background-color: transparent;
                border: none;
            }}
            
            QScrollArea QWidget {{
                background-color: transparent;
            }}
            
            {styled_scrollbar}
        """
    