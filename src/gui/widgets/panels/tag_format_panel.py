"""
Tag Format Customization Panel

Panel for customizing tag format and layout options.
"""

from PyQt5.QtWidgets import QVBoxLayout, QLabel, QFrame, QSizePolicy, QCheckBox, QWidget, QComboBox, QHBoxLayout, QPushButton, QColorDialog, QSpinBox
from PyQt5.QtCore import Qt, pyqtSignal
from PyQt5.QtGui import QColor, QPalette, QPainter, QFont
from ..styles import CHECKBOX_STYLE


class CustomComboBox(QComboBox):
    """Custom QComboBox with visible dropdown arrow."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
    
    def paintEvent(self, event):
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Draw dropdown arrow
        arrow_rect = self.rect()
        arrow_rect.setLeft(arrow_rect.right() - 20)  # 20px from right edge
        
        painter.setPen(QColor("#666"))
        painter.setFont(QFont("Arial", 8))
        
        # Draw ▼ character
        painter.drawText(arrow_rect, Qt.AlignCenter, "▼")


class CustomSpinBox(QSpinBox):
    """Custom QSpinBox with visible up/down arrows."""
    
    def __init__(self, parent=None):
        super().__init__(parent)
    
    def paintEvent(self, event):
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # Get the button rectangles using the correct method signature
        from PyQt5.QtWidgets import QStyleOptionSpinBox
        opt = QStyleOptionSpinBox()
        self.initStyleOption(opt)
        
        up_rect = self.style().subControlRect(
            self.style().CC_SpinBox, 
            opt, 
            self.style().SC_SpinBoxUp, 
            self
        )
        down_rect = self.style().subControlRect(
            self.style().CC_SpinBox, 
            opt, 
            self.style().SC_SpinBoxDown, 
            self
        )
        
        # Draw up arrow
        painter.setPen(QColor("#666"))
        painter.setFont(QFont("Arial", 8))
        painter.drawText(up_rect, Qt.AlignCenter, "▲")
        
        # Draw down arrow
        painter.drawText(down_rect, Qt.AlignCenter, "▼")


class TagFormatPanel(QWidget):
    """
    Panel for tag format customization.
    
    Allows users to customize the format and layout of generated tags.
    """
    
    # Signal emitted when non-detect setting changes
    non_detect_setting_changed = pyqtSignal(bool)
    
    # Signal emitted when date format changes
    date_format_changed = pyqtSignal(str)
    
    # Signal emitted when date column header text changes
    date_header_text_changed = pyqtSignal(str)
    
    # Signal emitted when center analyte names setting changes
    center_analyte_names_changed = pyqtSignal(bool)
    
    # Signal emitted when header fill color changes
    header_fill_color_changed = pyqtSignal(str)
    
    # Signal emitted when exceedance fill color changes
    exceedance_fill_color_changed = pyqtSignal(str)
    
    # Signal emitted when font family changes
    font_family_changed = pyqtSignal(str)
    
    # Signal emitted when font size changes
    font_size_changed = pyqtSignal(int)
    
    def __init__(self):
        super().__init__()
        self._setup_ui()
    
    def _setup_ui(self):
        """Set up the tag format panel UI."""
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(8)
        
        # Section title - moved outside the panel
        title_label = QLabel("Tag Format Options")
        title_label.setStyleSheet("""
            QLabel {
                font-weight: bold;
                font-size: 13px;
                color: #333;
                padding: 2px 0;
            }
        """)
        main_layout.addWidget(title_label)
        
        # Panel frame
        self.panel_frame = QFrame()
        self.panel_frame.setFrameStyle(QFrame.Box)
        self.panel_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Preferred)
        self.panel_frame.setMinimumWidth(200)
        self.panel_frame.setStyleSheet("""
            QFrame {
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                background-color: white;
                padding: 15px;
            }
        """)
        
        panel_layout = QVBoxLayout(self.panel_frame)
        panel_layout.setContentsMargins(15, 15, 15, 15)
        panel_layout.setSpacing(12)
        
        # Non-detect values checkbox
        self.non_detect_checkbox = QCheckBox("Show Non-Detect Values as ND")
        self.non_detect_checkbox.setStyleSheet(CHECKBOX_STYLE)
        self.non_detect_checkbox.setToolTip(
            "When enabled, values that start with '<' and end with 'U' will be displayed as 'ND' in the generated tags."
        )
        self.non_detect_checkbox.toggled.connect(self._on_non_detect_toggled)
        panel_layout.addWidget(self.non_detect_checkbox)
        
        # Center analyte names checkbox
        self.center_analyte_names_checkbox = QCheckBox("Center Analyte Names")
        self.center_analyte_names_checkbox.setStyleSheet(CHECKBOX_STYLE)
        self.center_analyte_names_checkbox.setToolTip(
            "When enabled, analyte names will be centered in their cells on the generated tags."
        )
        self.center_analyte_names_checkbox.toggled.connect(self._on_center_analyte_names_toggled)
        panel_layout.addWidget(self.center_analyte_names_checkbox)
        
        # Date format selection
        date_format_layout = QHBoxLayout()
        date_format_layout.setContentsMargins(0, 0, 0, 0)
        date_format_layout.setSpacing(8)
        
        date_format_label = QLabel("Date Format:")
        date_format_label.setStyleSheet("""
            QLabel {
                color: #333;
                font-size: 12px;
                min-width: 120px;
                background-color: transparent;
                border: none;
                padding: 0;
                margin: 0;
            }
        """)
        date_format_layout.addWidget(date_format_label)
        
        self.date_format_combo = CustomComboBox()
        self.date_format_combo.setStyleSheet("""
            QComboBox {
                border: 1px solid #ccc;
                border-radius: 4px;
                padding: 6px 8px;
                background-color: white;
                font-size: 12px;
                min-width: 120px;
            }
            QComboBox::drop-down {
                border: none;
                width: 20px;
            }
            QComboBox QAbstractItemView {
                border: 1px solid #ccc;
                background-color: white;
                selection-background-color: #e3f2fd;
            }
        """)
        
        # Add date format options
        self.date_format_options = [
            ("YYYY-MM-DD", "2023-12-25"),
            ("MM/DD/YYYY", "12/25/2023"),
            ("DD/MM/YYYY", "25/12/2023"),
            ("MM-DD-YYYY", "12-25-2023"),
            ("DD-MM-YYYY", "25-12-2023"),
            ("MMM DD, YYYY", "Dec 25, 2023"),
            ("MMMM DD, YYYY", "December 25, 2023"),
            ("YYYY/MM/DD", "2023/12/25"),
            ("MMMM, YYYY", "March, 2025"),
            ("MMM, YYYY", "Mar, 2025")
        ]
        
        for format_name, example in self.date_format_options:
            self.date_format_combo.addItem(f"{format_name} ({example})", format_name)
        
        # Set default selection
        self.date_format_combo.setCurrentText("YYYY-MM-DD (2023-12-25)")
        
        self.date_format_combo.currentTextChanged.connect(self._on_date_format_changed)
        date_format_layout.addWidget(self.date_format_combo)
        date_format_layout.addStretch()
        
        panel_layout.addLayout(date_format_layout)
        
        # Date column header text customization
        date_header_layout = QHBoxLayout()
        date_header_layout.setContentsMargins(0, 0, 0, 0)
        date_header_layout.setSpacing(8)
        
        date_header_label = QLabel("Header Cell:")
        date_header_label.setStyleSheet("""
            QLabel {
                color: #333;
                font-size: 12px;
                min-width: 120px;
                background-color: transparent;
                border: none;
                padding: 0;
                margin: 0;
            }
        """)
        date_header_layout.addWidget(date_header_label)
        
        from PyQt5.QtWidgets import QLineEdit
        self.date_header_text_edit = QLineEdit()
        self.date_header_text_edit.setStyleSheet("""
            QLineEdit {
                border: 1px solid #ccc;
                border-radius: 4px;
                padding: 6px 8px;
                background-color: white;
                font-size: 12px;
                min-width: 120px;
            }
        """)
        self.date_header_text_edit.setText("Analyte")
        self.date_header_text_edit.setToolTip(
            "Text to display in the first column of the date header row in generated tags."
        )
        self.date_header_text_edit.textChanged.connect(self._on_date_header_text_changed)
        date_header_layout.addWidget(self.date_header_text_edit)
        date_header_layout.addStretch()
        
        panel_layout.addLayout(date_header_layout)
        
        # Header fill color customization
        header_color_layout = QHBoxLayout()
        header_color_layout.setContentsMargins(0, 0, 0, 0)
        header_color_layout.setSpacing(8)
        
        header_color_label = QLabel("Header Fill Color:")
        header_color_label.setStyleSheet("""
            QLabel {
                color: #333;
                font-size: 12px;
                min-width: 120px;
                background-color: transparent;
                border: none;
                padding: 0;
                margin: 0;
            }
        """)
        header_color_layout.addWidget(header_color_label)
        
        # Color preview button
        self.color_preview_button = QPushButton()
        self.color_preview_button.setFixedSize(60, 24)
        self.color_preview_button.setStyleSheet("""
            QPushButton {
                border: 1px solid #ccc;
                border-radius: 4px;
                background-color: #E0E0E0;
            }
            QPushButton:hover {
                border-color: #999;
            }
        """)
        self.color_preview_button.clicked.connect(self._on_color_button_clicked)
        self.color_preview_button.setToolTip("Click to change header fill color")
        header_color_layout.addWidget(self.color_preview_button)
        
        # Color name label
        self.color_name_label = QLabel("#E0E0E0")
        self.color_name_label.setStyleSheet("""
            QLabel {
                color: #333;
                font-size: 11px;
                background-color: transparent;
                border: none;
                padding: 0;
                margin: 0;
            }
        """)
        header_color_layout.addWidget(self.color_name_label)
        header_color_layout.addStretch()
        
        panel_layout.addLayout(header_color_layout)
        
        # Exceedance fill color customization
        exceedance_color_layout = QHBoxLayout()
        exceedance_color_layout.setContentsMargins(0, 0, 0, 0)
        exceedance_color_layout.setSpacing(8)
        
        exceedance_color_label = QLabel("Exceedance Fill Color:")
        exceedance_color_label.setStyleSheet("""
            QLabel {
                color: #333;
                font-size: 12px;
                min-width: 120px;
                background-color: transparent;
                border: none;
                padding: 0;
                margin: 0;
            }
        """)
        exceedance_color_layout.addWidget(exceedance_color_label)
        
        # Color preview button
        self.exceedance_color_preview_button = QPushButton()
        self.exceedance_color_preview_button.setFixedSize(60, 24)
        self.exceedance_color_preview_button.setStyleSheet("""
            QPushButton {
                border: 1px solid #ccc;
                border-radius: 4px;
                background-color: #999999;
            }
            QPushButton:hover {
                border-color: #999;
            }
        """)
        self.exceedance_color_preview_button.clicked.connect(self._on_exceedance_color_button_clicked)
        self.exceedance_color_preview_button.setToolTip("Click to change exceedance fill color")
        exceedance_color_layout.addWidget(self.exceedance_color_preview_button)
        
                # Color name label
        self.exceedance_color_name_label = QLabel("#999999")
        self.exceedance_color_name_label.setStyleSheet("""
            QLabel {
                color: #333;
                font-size: 11px;
                background-color: transparent;
                border: none;
                padding: 0;
                margin: 0;
                }
        """)
        exceedance_color_layout.addWidget(self.exceedance_color_name_label)
        exceedance_color_layout.addStretch()
        
        panel_layout.addLayout(exceedance_color_layout)
        
        # Font family selection
        font_family_layout = QHBoxLayout()
        font_family_layout.setContentsMargins(0, 0, 0, 0)
        font_family_layout.setSpacing(8)
        
        font_family_label = QLabel("Font Family:")
        font_family_label.setStyleSheet("""
            QLabel {
                color: #333;
                font-size: 12px;
                min-width: 120px;
                background-color: transparent;
                border: none;
                padding: 0;
                margin: 0;
            }
        """)
        font_family_layout.addWidget(font_family_label)
        
        self.font_family_combo = CustomComboBox()
        self.font_family_combo.setStyleSheet("""
            QComboBox {
                border: 1px solid #ccc;
                border-radius: 4px;
                padding: 6px 8px;
                background-color: white;
                font-size: 12px;
                min-width: 120px;
            }
            QComboBox::drop-down {
                border: none;
                width: 20px;
            }
            QComboBox QAbstractItemView {
                border: 1px solid #ccc;
                background-color: white;
                selection-background-color: #e3f2fd;
            }
        """)
        
        # Add common font options
        self.font_family_options = [
            "Arial",
            "Calibri", 
            "Times New Roman",
            "Helvetica",
            "Verdana",
            "Georgia",
            "Tahoma",
            "Trebuchet MS",
            "Courier New",
            "Impact"
        ]
        
        for font_name in self.font_family_options:
            self.font_family_combo.addItem(font_name)
        
        # Set default selection
        self.font_family_combo.setCurrentText("Arial")
        
        self.font_family_combo.currentTextChanged.connect(self._on_font_family_changed)
        font_family_layout.addWidget(self.font_family_combo)
        font_family_layout.addStretch()
        
        panel_layout.addLayout(font_family_layout)
        
        # Font size selection
        font_size_layout = QHBoxLayout()
        font_size_layout.setContentsMargins(0, 0, 0, 0)
        font_size_layout.setSpacing(8)
        
        font_size_label = QLabel("Font Size:")
        font_size_label.setStyleSheet("""
            QLabel {
                color: #333;
                font-size: 12px;
                min-width: 120px;
                background-color: transparent;
                border: none;
                padding: 0;
                margin: 0;
            }
        """)
        font_size_layout.addWidget(font_size_label)
        
        self.font_size_spinner = CustomSpinBox()
        self.font_size_spinner.setStyleSheet("""
            QSpinBox {
                border: 1px solid #ccc;
                border-radius: 4px;
                padding: 6px 8px;
                background-color: white;
                font-size: 12px;
                min-width: 80px;
            }
            QSpinBox::up-button, QSpinBox::down-button {
                width: 16px;
                border: none;
                background-color: #f0f0f0;
            }
            QSpinBox::up-button:hover, QSpinBox::down-button:hover {
                background-color: #e0e0e0;
            }
        """)
        self.font_size_spinner.setRange(6, 72)  # Reasonable font size range
        self.font_size_spinner.setValue(10)  # Default font size
        self.font_size_spinner.setSuffix(" pt")
        self.font_size_spinner.valueChanged.connect(self._on_font_size_changed)
        font_size_layout.addWidget(self.font_size_spinner)
        font_size_layout.addStretch()
        
        panel_layout.addLayout(font_size_layout)
        
        # Add some spacing
        panel_layout.addStretch()
        
        main_layout.addWidget(self.panel_frame)
    
    def _on_non_detect_toggled(self, checked: bool):
        """Handle non-detect checkbox toggle."""
        self.non_detect_setting_changed.emit(checked)
    
    def _on_date_format_changed(self, text: str):
        """Handle date format dropdown change."""
        # Extract the format name from the display text
        for format_name, example in self.date_format_options:
            if f"{format_name} ({example})" == text:
                self.date_format_changed.emit(format_name)
                break
    
    def _on_date_header_text_changed(self, text: str):
        """Handle date header text change."""
        self.date_header_text_changed.emit(text)
    
    def _on_center_analyte_names_toggled(self, checked: bool):
        """Handle center analyte names checkbox toggle."""
        self.center_analyte_names_changed.emit(checked)
    
    def _on_color_button_clicked(self):
        """Handle color button click to open color dialog."""
        current_color = QColor(self.get_header_fill_color())
        color = QColorDialog.getColor(current_color, self, "Select Header Fill Color")
        
        if color.isValid():
            self.set_header_fill_color(color.name())
            self.header_fill_color_changed.emit(color.name())
    
    def _on_exceedance_color_button_clicked(self):
        """Handle exceedance color button click to open color dialog."""
        current_color = QColor(self.get_exceedance_fill_color())
        color = QColorDialog.getColor(current_color, self, "Select Exceedance Fill Color")
        
        if color.isValid():
            self.set_exceedance_fill_color(color.name())
            self.exceedance_fill_color_changed.emit(color.name())
    
    def _on_font_family_changed(self, text: str):
        """Handle font family dropdown change."""
        self.font_family_changed.emit(text)
    
    def _on_font_size_changed(self, value: int):
        """Handle font size spinner change."""
        self.font_size_changed.emit(value)
    
    def set_non_detect_setting(self, enabled: bool):
        """
        Set the non-detect checkbox state.
        
        Args:
            enabled: True to enable the setting, False to disable
        """
        self.non_detect_checkbox.setChecked(enabled)
    
    def get_non_detect_setting(self) -> bool:
        """
        Get the current non-detect setting.
        
        Returns:
            True if the setting is enabled, False otherwise
        """
        return self.non_detect_checkbox.isChecked()
    
    def set_date_format(self, date_format: str):
        """
        Set the date format dropdown selection.
        
        Args:
            date_format: The date format string to select
        """
        for i, (format_name, example) in enumerate(self.date_format_options):
            if format_name == date_format:
                self.date_format_combo.setCurrentIndex(i)
                break
    
    def get_date_format(self) -> str:
        """
        Get the current date format setting.
        
        Returns:
            The selected date format string
        """
        current_text = self.date_format_combo.currentText()
        for format_name, example in self.date_format_options:
            if f"{format_name} ({example})" == current_text:
                return format_name
        return "YYYY-MM-DD"  # Default fallback
    
    def set_date_header_text(self, text: str):
        """
        Set the date header text.
        
        Args:
            text: The text to display in the date column header
        """
        self.date_header_text_edit.setText(text)
    
    def get_date_header_text(self) -> str:
        """
        Get the current date header text setting.
        
        Returns:
            The current date header text
        """
        return self.date_header_text_edit.text()
    
    def set_center_analyte_names_setting(self, enabled: bool):
        """
        Set the center analyte names checkbox state.
        
        Args:
            enabled: True to enable the setting, False to disable
        """
        self.center_analyte_names_checkbox.setChecked(enabled)
    
    def get_center_analyte_names_setting(self) -> bool:
        """
        Get the current center analyte names setting.
        
        Returns:
            True if the setting is enabled, False otherwise
        """
        return self.center_analyte_names_checkbox.isChecked()
    
    def set_header_fill_color(self, color: str):
        """
        Set the header fill color.
        
        Args:
            color: The hex color string (e.g., "#E0E0E0")
        """
        # Update the color preview button
        self.color_preview_button.setStyleSheet(f"""
            QPushButton {{
                border: 1px solid #ccc;
                border-radius: 4px;
                background-color: {color};
            }}
            QPushButton:hover {{
                border-color: #999;
            }}
        """)
        
        # Update the color name label
        self.color_name_label.setText(color.upper())
    
    def get_header_fill_color(self) -> str:
        """
        Get the current header fill color setting.
        
        Returns:
            The current header fill color as hex string
        """
        # Extract color from the button's stylesheet
        stylesheet = self.color_preview_button.styleSheet()
        if "background-color:" in stylesheet:
            # Find the background-color value
            start = stylesheet.find("background-color:") + len("background-color:")
            end = stylesheet.find(";", start)
            if end == -1:
                end = stylesheet.find("}", start)
            if end != -1:
                color = stylesheet[start:end].strip()
                return color
        return "#E0E0E0"  # Default fallback
    
    def set_exceedance_fill_color(self, color: str):
        """
        Set the exceedance fill color.
        
        Args:
            color: The hex color string (e.g., "#CCCCCC")
        """
        # Update the color preview button
        self.exceedance_color_preview_button.setStyleSheet(f"""
            QPushButton {{
                border: 1px solid #ccc;
                border-radius: 4px;
                background-color: {color};
            }}
            QPushButton:hover {{
                border-color: #999;
            }}
        """)
        
        # Update the color name label
        self.exceedance_color_name_label.setText(color.upper())
    
    def get_exceedance_fill_color(self) -> str:
        """
        Get the current exceedance fill color setting.
        
        Returns:
            The current exceedance fill color as hex string
        """
        # Extract color from the button's stylesheet
        stylesheet = self.exceedance_color_preview_button.styleSheet()
        if "background-color:" in stylesheet:
            # Find the background-color value
            start = stylesheet.find("background-color:") + len("background-color:")
            end = stylesheet.find(";", start)
            if end == -1:
                end = stylesheet.find("}", start)
            if end != -1:
                color = stylesheet[start:end].strip()
                return color
        return "#999999"  # Default fallback
    
    def set_font_family(self, font_family: str):
        """
        Set the font family dropdown selection.
        
        Args:
            font_family: The font family name to select
        """
        if font_family in self.font_family_options:
            self.font_family_combo.setCurrentText(font_family)
    
    def get_font_family(self) -> str:
        """
        Get the current font family setting.
        
        Returns:
            The selected font family name
        """
        return self.font_family_combo.currentText()
    
    def set_font_size(self, font_size: int):
        """
        Set the font size spinner value.
        
        Args:
            font_size: The font size in points
        """
        self.font_size_spinner.setValue(font_size)
    
    def get_font_size(self) -> int:
        """
        Get the current font size setting.
        
        Returns:
            The current font size in points
        """
        return self.font_size_spinner.value() 