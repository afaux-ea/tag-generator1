"""
Analyte Name Customization Panel

Panel for customizing analyte display names in generated tags.
"""

from PyQt5.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel, QFrame, 
                             QLineEdit, QPushButton, QSizePolicy, QListWidget, QListWidgetItem)
from PyQt5.QtCore import Qt, pyqtSignal, QSize

from ....logic.customization_service import CustomizationService


class AnalyteNamePanel(QWidget):
    """
    Panel for analyte name customization.
    
    Allows users to customize how analyte names appear on generated tags.
    """
    
    # Signal emitted when analyte name mappings change
    analyte_mapping_changed = pyqtSignal()
    
    def __init__(self, customization_service: CustomizationService = None):
        super().__init__()
        self.customization_service = customization_service or CustomizationService()
        self.selected_analytes = []
        self.analyte_widgets = {}  # Maps analyte name to its widget
        self._setup_ui()
    
    def _setup_ui(self):
        """Set up the analyte name panel UI."""
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(8)
        
        # Section title
        title_label = QLabel("Analyte Name Display")
        title_label.setStyleSheet("""
            QLabel {
                font-weight: bold;
                font-size: 13px;
                color: #333;
                padding: 2px 0;
            }
        """)
        main_layout.addWidget(title_label)
        
        # List widget for analyte mappings (similar to LocationPanel)
        self.listbox = QListWidget()
        self.listbox.setMinimumHeight(200)
        self.listbox.setUniformItemSizes(False)  # Allow variable item sizes
        self.listbox.setStyleSheet("""
            QListWidget {
                border: 1px solid #e0e0e0;
                border-radius: 6px;
                background-color: white;
                padding: 4px;
                font-size: 11px;
            }
            QListWidget::item {
                padding: 6px;  /* Increased padding from 4px to 6px */
                border-bottom: 1px solid #f0f0f0;
                min-height: 60px;  /* Increased from 40px to 60px */
            }
            QListWidget::item:selected {
                background-color: #e3f2fd;
                color: #1976d2;
            }
            QListWidget::item:hover {
                background-color: #f5f5f5;
            }
        """)
        main_layout.addWidget(self.listbox)
    
    def _refresh_analyte_widgets(self):
        """Refresh the analyte mapping widgets based on current selections."""
        print(f"DEBUG: _refresh_analyte_widgets called with {len(self.selected_analytes)} analytes: {self.selected_analytes}")
        
        # Clear existing widgets
        for widget in self.analyte_widgets.values():
            widget.setParent(None)
        self.analyte_widgets.clear()
        
        # Clear listbox
        self.listbox.clear()
        
        if not self.selected_analytes:
            print("DEBUG: No analytes selected, adding placeholder")
            self._add_analyte_placeholder()
            return
        
        print(f"DEBUG: Creating widgets for {len(self.selected_analytes)} analytes")
        # Create widgets for each selected analyte
        for analyte_name in sorted(self.selected_analytes):
            print(f"DEBUG: Creating widget for analyte: {analyte_name}")
            widget = self._create_analyte_widget(analyte_name)
            self.analyte_widgets[analyte_name] = widget
            
            # Create list item and set widget
            item = QListWidgetItem()
            item.setSizeHint(QSize(widget.sizeHint().width(), 60))  # Increased height from 50 to 60 pixels
            self.listbox.addItem(item)
            self.listbox.setItemWidget(item, widget)
            
            # Force widget to update its size
            widget.updateGeometry()
            print(f"DEBUG: Added widget for {analyte_name} to listbox")
        
        # Force listbox to update its layout
        self.listbox.updateGeometry()
        self.listbox.viewport().update()
        print(f"DEBUG: Listbox now has {self.listbox.count()} items")
    
    def _add_analyte_placeholder(self):
        """Add placeholder text when no analytes are selected."""
        placeholder_label = QLabel("No analytes selected.\nSelect analytes in the Analytes panel to customize their display names.")
        placeholder_label.setAlignment(Qt.AlignCenter)
        placeholder_label.setStyleSheet("""
            QLabel {
                color: #999;
                font-size: 11px;
                font-style: italic;
                padding: 20px;
                background-color: transparent;
                border: none;
            }
        """)
        
        item = QListWidgetItem()
        self.listbox.addItem(item)
        self.listbox.setItemWidget(item, placeholder_label)
    
    def _create_analyte_widget(self, analyte_name: str) -> QWidget:
        """
        Create a widget for a single analyte mapping.
        
        Args:
            analyte_name: The original analyte name
            
        Returns:
            Widget containing the analyte mapping controls
        """
        widget = QFrame()
        widget.setFrameStyle(QFrame.NoFrame)
        widget.setMinimumHeight(50)  # Increased from 40 to 50 to accommodate taller text fields
        widget.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)  # Expand horizontally, fixed height
        widget.setStyleSheet("""
            QFrame {
                background-color: transparent;
                border: none;
                padding: 4px;
            }
        """)
        
        layout = QHBoxLayout(widget)
        layout.setContentsMargins(8, 8, 8, 8)
        layout.setSpacing(10)
        
        # Original name display
        original_name_label = QLabel(analyte_name)
        original_name_label.setMinimumWidth(120)  # Ensure minimum width
        original_name_label.setSizePolicy(QSizePolicy.Preferred, QSizePolicy.Fixed)
        original_name_label.setStyleSheet("""
            QLabel {
                color: #333;
                font-size: 11px;
                padding: 4px 8px;
                background-color: #f5f5f5;
                border-radius: 3px;
                min-width: 100px;
            }
        """)
        layout.addWidget(original_name_label)
        
        # Arrow
        arrow_label = QLabel("→")
        arrow_label.setSizePolicy(QSizePolicy.Fixed, QSizePolicy.Fixed)
        arrow_label.setStyleSheet("""
            QLabel {
                color: #007acc;
                font-size: 14px;
                font-weight: bold;
                padding: 0 8px;
            }
        """)
        layout.addWidget(arrow_label)
        
        # Custom name input
        custom_input = QLineEdit()
        custom_input.setPlaceholderText("Enter custom name...")
        custom_input.setMinimumWidth(150)  # Ensure minimum width
        custom_input.setMinimumHeight(25)  # Ensure minimum height to prevent text cutoff
        custom_input.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Fixed)
        custom_input.setStyleSheet("""
            QLineEdit {
                border: 1px solid #ddd;
                border-radius: 3px;
                padding: 6px 8px;  /* Increased vertical padding from 4px to 6px */
                font-size: 11px;
                background-color: white;
                line-height: 1.2;  /* Ensure proper line height */
            }
            QLineEdit:focus {
                border-color: #007acc;
                background-color: #f8f9ff;
            }
        """)
        
        # Set current value if it exists
        current_display_name = self.customization_service.get_analyte_display_name(analyte_name)
        if current_display_name != analyte_name:
            custom_input.setText(current_display_name)
        
        # Connect text changed signal
        custom_input.textChanged.connect(
            lambda text, name=analyte_name: self._on_analyte_name_changed(name, text)
        )
        
        layout.addWidget(custom_input, 1)  # Give input field more space
        
        return widget
    
    def _on_analyte_name_changed(self, analyte_name: str, display_name: str):
        """
        Handle changes to analyte display names.
        
        Args:
            analyte_name: The original analyte name
            display_name: The new display name
        """
        self.customization_service.update_analyte_mapping(analyte_name, display_name)
        self.analyte_mapping_changed.emit()
    
    def update_selected_analytes(self, selected_analytes: list):
        """
        Update the analyte name section with currently selected analytes.
        
        Args:
            selected_analytes: List of selected analyte names
        """
        print(f"DEBUG: update_selected_analytes called with {len(selected_analytes)} analytes: {selected_analytes}")
        print(f"DEBUG: Selected analytes details:")
        for i, analyte in enumerate(selected_analytes):
            print(f"  {i+1}: '{analyte}' (type: {type(analyte)}, length: {len(analyte) if analyte else 0})")
        self.selected_analytes = selected_analytes
        self._refresh_analyte_widgets()
    
    def apply_customization_settings(self, settings):
        """
        Apply customization settings to the panel.
        
        Args:
            settings: CustomizationSettings object
        """
        self.customization_service.update_settings(settings)
        self._refresh_analyte_widgets() 