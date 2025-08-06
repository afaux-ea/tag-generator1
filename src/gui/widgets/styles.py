"""
Styles Module

Contains centralized CSS styling constants for all GUI widgets.
"""

# Color constants
PRIMARY_COLOR = "#2E86AB"
PRIMARY_HOVER_COLOR = "#1F5F7A"
PRIMARY_PRESSED_COLOR = "#1A4A5F"
DISABLED_COLOR = "#cccccc"
DISABLED_TEXT_COLOR = "#666666"
BORDER_COLOR = "#ccc"
BACKGROUND_COLOR = "white"
ALTERNATE_BACKGROUND_COLOR = "#f9f9f9"
SELECTED_BACKGROUND_COLOR = "#e3f2fd"
TEXT_COLOR = "#333"
LIGHT_GRAY = "#eee"

# Common styles
COMMON_LABEL_STYLE = "font-weight: bold; color: #333;"
PANEL_TITLE_STYLE = "font-weight: bold; font-size: 14px; color: #333;"

# LineEdit styles
LINE_EDIT_STYLE = f"""
    QLineEdit {{
        border: 1px solid {BORDER_COLOR};
        border-radius: 4px;
        padding: 8px;
        background-color: {BACKGROUND_COLOR};
    }}
"""

# Button styles
PRIMARY_BUTTON_STYLE = f"""
    QPushButton {{
        background-color: {PRIMARY_COLOR};
        color: white;
        border: none;
        border-radius: 4px;
        font-weight: bold;
    }}
    QPushButton:hover {{
        background-color: {PRIMARY_HOVER_COLOR};
    }}
    QPushButton:pressed {{
        background-color: {PRIMARY_PRESSED_COLOR};
    }}
"""

PRIMARY_BUTTON_SMALL_STYLE = f"""
    QPushButton {{
        background-color: {PRIMARY_COLOR};
        color: white;
        border: none;
        border-radius: 4px;
        font-weight: bold;
        font-size: 12px;
    }}
    QPushButton:hover {{
        background-color: {PRIMARY_HOVER_COLOR};
    }}
    QPushButton:pressed {{
        background-color: {PRIMARY_PRESSED_COLOR};
    }}
    QPushButton:disabled {{
        background-color: {DISABLED_COLOR};
        color: {DISABLED_TEXT_COLOR};
    }}
"""

EXPORT_BUTTON_STYLE = f"""
    QPushButton {{
        background-color: {DISABLED_COLOR};
        color: {DISABLED_TEXT_COLOR};
        border: none;
        border-radius: 4px;
        font-weight: bold;
        font-size: 12px;
    }}
    QPushButton:hover {{
        background-color: #bbbbbb;
    }}
    QPushButton:pressed {{
        background-color: #aaaaaa;
    }}
    QPushButton:enabled {{
        background-color: {PRIMARY_COLOR};
        color: white;
    }}
    QPushButton:enabled:hover {{
        background-color: {PRIMARY_HOVER_COLOR};
    }}
"""

# CheckBox styles
CHECKBOX_STYLE = f"""
    QCheckBox {{
        color: {TEXT_COLOR};
        padding: 8px;
        spacing: 8px;
        min-height: 20px;
    }}
"""

CHECKBOX_BOLD_STYLE = f"""
    QCheckBox {{
        color: {TEXT_COLOR};
        font-weight: bold;
    }}
"""

# ListWidget styles
LIST_WIDGET_STYLE = f"""
    QListWidget {{
        border: 1px solid {BORDER_COLOR};
        border-radius: 4px;
        background-color: {BACKGROUND_COLOR};
        alternate-background-color: {ALTERNATE_BACKGROUND_COLOR};
    }}
    QListWidget::item {{
        padding: 4px;
        border-bottom: 1px solid {LIGHT_GRAY};
        min-height: 24px;
    }}
    QListWidget::item:selected {{
        background-color: {SELECTED_BACKGROUND_COLOR};
        color: {TEXT_COLOR};
    }}
""" 