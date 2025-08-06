"""
File Selector Widget

Widget for selecting input Excel files with file path display and browse button.
"""

from PyQt5.QtWidgets import QWidget, QHBoxLayout, QLabel, QPushButton, QLineEdit, QFileDialog
from PyQt5.QtCore import pyqtSignal

from .styles import COMMON_LABEL_STYLE, LINE_EDIT_STYLE, PRIMARY_BUTTON_STYLE


class FileSelector(QWidget):
    """
    Widget for selecting input Excel files.
    
    Contains a file path display and browse button.
    """
    
    file_selected = pyqtSignal(str)  # Emits file path when file is selected
    
    def __init__(self):
        super().__init__()
        self._setup_ui()
        self._connect_signals()
    
    def _setup_ui(self):
        """Set up the file selector UI."""
        layout = QHBoxLayout()
        layout.setContentsMargins(0, 0, 0, 0)
        layout.setSpacing(10)
        
        # File label
        file_label = QLabel("Select File:")
        file_label.setStyleSheet(COMMON_LABEL_STYLE)
        
        # File path display
        self.path_display = QLineEdit()
        self.path_display.setPlaceholderText("Select an Excel file...")
        self.path_display.setReadOnly(True)
        self.path_display.setMinimumWidth(400)
        self.path_display.setStyleSheet(LINE_EDIT_STYLE)
        
        # Browse button
        self.browse_button = QPushButton("Browse")
        self.browse_button.setFixedWidth(80)
        self.browse_button.setFixedHeight(35)
        self.browse_button.setStyleSheet(PRIMARY_BUTTON_STYLE)
        
        layout.addWidget(file_label)
        layout.addWidget(self.path_display, 1)
        layout.addWidget(self.browse_button)
        
        self.setLayout(layout)
    
    def _connect_signals(self):
        """Connect widget signals."""
        self.browse_button.clicked.connect(self._browse_file)
    
    def _browse_file(self):
        """Open file dialog to select Excel file."""
        file_path, _ = QFileDialog.getOpenFileName(
            self,
            "Select Excel File",
            "",
            "Excel Files (*.xlsx *.xls);;All Files (*)"
        )
        if file_path:
            self.path_display.setText(file_path)
            self.file_selected.emit(file_path) 