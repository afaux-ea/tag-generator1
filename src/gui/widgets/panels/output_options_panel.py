"""
Output Options Customization Panel

Panel for customizing output file settings and naming.
"""

from PyQt5.QtWidgets import QVBoxLayout, QLabel, QFrame, QSizePolicy, QWidget
from PyQt5.QtCore import Qt


class OutputOptionsPanel(QWidget):
    """
    Panel for output options customization.
    
    Allows users to customize output file settings and naming.
    """
    
    def __init__(self):
        super().__init__()
        self._setup_ui()
    
    def _setup_ui(self):
        """Set up the output options panel UI."""
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(8)
        
        # Section title - moved outside the panel
        title_label = QLabel("Output Options")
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
        
        # Placeholder content
        placeholder_label = QLabel("Output options customization will be added here in the future.\n\nFuture features may include:\n• File naming conventions\n• Output directory preferences\n• Excel formatting options\n• Export settings")
        placeholder_label.setAlignment(Qt.AlignCenter)
        placeholder_label.setWordWrap(True)
        placeholder_label.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        placeholder_label.setStyleSheet("""
            QLabel {
                color: #999;
                font-size: 12px;
                font-style: italic;
                padding: 30px;
                background-color: #f9f9f9;
                border: 1px dashed #ddd;
                border-radius: 4px;
                line-height: 1.4;
                margin: 10px;
            }
        """)
        panel_layout.addWidget(placeholder_label)
        
        main_layout.addWidget(self.panel_frame) 