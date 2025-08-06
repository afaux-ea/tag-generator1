"""
Control Buttons Widget

Widget containing the main control buttons for the application.
"""

from PyQt5.QtWidgets import QWidget, QHBoxLayout, QPushButton
from PyQt5.QtCore import pyqtSignal

from .styles import PRIMARY_BUTTON_SMALL_STYLE, EXPORT_BUTTON_STYLE


class ControlButtons(QWidget):
    """
    Widget containing the main control buttons.
    
    Includes "Save Tags" and "Export All Tags" buttons.
    """
    
    save_tags_clicked = pyqtSignal()
    export_excel_clicked = pyqtSignal()
    
    def __init__(self):
        super().__init__()
        self._setup_ui()
        self._connect_signals()
    
    def _setup_ui(self):
        """Set up the control buttons UI."""
        layout = QHBoxLayout()
        layout.setContentsMargins(0, 10, 0, 0)
        layout.setSpacing(10)
        
        # Save Tags button
        self.save_button = QPushButton("Save Tags")
        self.save_button.setEnabled(False)  # Disabled until selections are made
        self.save_button.setMinimumWidth(120)
        self.save_button.setMinimumHeight(35)
        self.save_button.setStyleSheet(PRIMARY_BUTTON_SMALL_STYLE)
        
        # Export All Tags button
        self.export_button = QPushButton("Export All Tags")
        self.export_button.setEnabled(False)  # Disabled until tags are saved
        self.export_button.setMinimumWidth(120)
        self.export_button.setMinimumHeight(35)
        self.export_button.setStyleSheet(EXPORT_BUTTON_STYLE)
        
        # Add buttons to layout
        layout.addStretch()
        layout.addWidget(self.save_button)
        layout.addWidget(self.export_button)
        
        self.setLayout(layout)
    
    def _connect_signals(self):
        """Connect button signals."""
        self.save_button.clicked.connect(self.save_tags_clicked.emit)
        self.export_button.clicked.connect(self.export_excel_clicked.emit)
    
    def enable_save_button(self, enabled=True):
        """Enable or disable the Save Tags button."""
        self.save_button.setEnabled(enabled)
    
    def enable_export_button(self, enabled=True):
        """Enable or disable the Export All Tags button."""
        self.export_button.setEnabled(enabled) 