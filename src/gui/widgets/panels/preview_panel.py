"""
Preview Panel

Panel for previewing generated tags before export.
Shows how tags will appear in Excel with navigation controls.
"""

from PyQt5.QtWidgets import (QVBoxLayout, QHBoxLayout, QLabel, QFrame, QSizePolicy, 
                             QWidget, QPushButton, QTableWidget, QTableWidgetItem, 
                             QHeaderView, QScrollArea)
from PyQt5.QtCore import Qt, pyqtSignal, QSize
from PyQt5.QtGui import QFont, QColor, QBrush
from ....logic.preview_service import PreviewService


class PreviewPanel(QWidget):
    """
    Panel for previewing generated tags.
    
    Shows a preview of how tags will appear when exported to Excel,
    with navigation controls to cycle through different tags.
    """
    
    # Signal emitted when preview data changes
    preview_updated = pyqtSignal()
    
    def __init__(self, preview_service: PreviewService = None):
        super().__init__()
        self.preview_service = preview_service
        self.preview_data = []
        self.current_preview_index = 0
        self._setup_ui()
    
    def _setup_ui(self):
        """Set up the preview panel UI."""
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(8)
        
        # Section title
        title_label = QLabel("Preview")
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
        self.panel_frame.setSizePolicy(QSizePolicy.Expanding, QSizePolicy.Expanding)
        self.panel_frame.setMinimumWidth(200)
        self.panel_frame.setMinimumHeight(400)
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
        
        # Preview table (moved to top to use more space)
        self._setup_preview_table(panel_layout)
        
        # Navigation controls (moved to bottom)
        self._setup_navigation_controls(panel_layout)
        
        main_layout.addWidget(self.panel_frame)
    
    def _setup_navigation_controls(self, layout):
        """Set up navigation controls for cycling through previews."""
        nav_layout = QHBoxLayout()
        nav_layout.setContentsMargins(0, 5, 0, 0)  # Add small top margin to separate from preview
        nav_layout.setSpacing(4)  # Reduce spacing between elements
        
        nav_layout.addStretch()
        
        # Previous button
        self.prev_button = QPushButton("←")
        self.prev_button.setFixedSize(24, 24)  # Make buttons smaller
        self.prev_button.setStyleSheet("""
            QPushButton {
                border: 1px solid #ccc;
                border-radius: 3px;
                background-color: #f8f9fa;
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #e9ecef;
            }
            QPushButton:pressed {
                background-color: #dee2e6;
            }
            QPushButton:disabled {
                background-color: #f8f9fa;
                color: #ccc;
                border-color: #e9ecef;
            }
        """)
        self.prev_button.clicked.connect(self._on_previous)
        nav_layout.addWidget(self.prev_button)
        
        # Preview counter
        self.counter_label = QLabel("0 / 0")
        self.counter_label.setAlignment(Qt.AlignCenter)
        self.counter_label.setStyleSheet("""
            QLabel {
                color: #333;
                font-size: 11px;
                font-weight: bold;
                min-width: 40px;
                max-width: 40px;
                padding: 2px 4px;
                background-color: #f8f9fa;
                border: 1px solid #ccc;
                border-radius: 3px;
            }
        """)
        nav_layout.addWidget(self.counter_label)
        
        # Next button
        self.next_button = QPushButton("→")
        self.next_button.setFixedSize(24, 24)  # Make buttons smaller
        self.next_button.setStyleSheet("""
            QPushButton {
                border: 1px solid #ccc;
                border-radius: 3px;
                background-color: #f8f9fa;
                font-weight: bold;
                font-size: 12px;
            }
            QPushButton:hover {
                background-color: #e9ecef;
            }
            QPushButton:pressed {
                background-color: #dee2e6;
            }
            QPushButton:disabled {
                background-color: #f8f9fa;
                color: #ccc;
                border-color: #e9ecef;
            }
        """)
        self.next_button.clicked.connect(self._on_next)
        nav_layout.addWidget(self.next_button)
        
        nav_layout.addStretch()
        layout.addLayout(nav_layout)
    
    def _setup_preview_table(self, layout):
        """Set up the preview table widget."""
        # Create table widget directly (no outer scroll area needed)
        self.preview_table = QTableWidget()
        
        # Set table properties
        self.preview_table.setAlternatingRowColors(False)  # Disable alternating colors to allow custom styling
        self.preview_table.setShowGrid(True)  # Enable grid to show borders
        self.preview_table.setGridStyle(Qt.SolidLine)
        self.preview_table.horizontalHeader().setVisible(False)  # Hide horizontal header completely
        self.preview_table.verticalHeader().setVisible(False)
        
        # Set row height to better utilize space
        self.preview_table.verticalHeader().setDefaultSectionSize(30)
        
        # Set minimum size and expand to fill available space
        self.preview_table.setMinimumHeight(300)
        
        # Set black grid color using stylesheet
        self.preview_table.setStyleSheet("""
            QTableWidget {
                gridline-color: black;
            }
        """)
        
        # Add table directly to layout (no scroll area wrapper)
        layout.addWidget(self.preview_table, 1)  # Give table all available space
    
    def _on_previous(self):
        """Handle previous button click."""
        if self.preview_data and self.current_preview_index > 0:
            self.current_preview_index -= 1
            self._update_preview_display()
    
    def _on_next(self):
        """Handle next button click."""
        if self.preview_data and self.current_preview_index < len(self.preview_data) - 1:
            self.current_preview_index += 1
            self._update_preview_display()
    
    def _update_preview_display(self):
        """Update the preview display with current data."""
        if not self.preview_data:
            self._show_empty_state()
            return
        
        preview = self.preview_data[self.current_preview_index]
        
        # Update counter
        self.counter_label.setText(f"{self.current_preview_index + 1} / {len(self.preview_data)}")
        
        # Update navigation buttons
        self.prev_button.setEnabled(self.current_preview_index > 0)
        self.next_button.setEnabled(self.current_preview_index < len(self.preview_data) - 1)
        
        # Update table
        self._populate_table(preview)
    
    def refresh_display(self):
        """Refresh the current preview display (useful when font settings change)."""
        if self.preview_data:
            self._update_preview_display()
    
    def _show_empty_state(self):
        """Show empty state when no preview data is available."""
        self.preview_table.setRowCount(0)
        self.preview_table.setColumnCount(0)
        self.counter_label.setText("0 / 0")
        self.prev_button.setEnabled(False)
        self.next_button.setEnabled(False)
    
    def _populate_table(self, preview):
        """Populate the table with preview data."""
        rows = preview['rows']
        total_columns = preview['total_columns']
        
        # Set table dimensions
        self.preview_table.setRowCount(len(rows))
        self.preview_table.setColumnCount(total_columns)
        
        # Don't set horizontal headers - we'll handle headers in the data rows
        # This eliminates the unwanted grey header bar
        
        # Populate rows
        for row_idx, row_data in enumerate(rows):
            values = row_data['values']
            is_highlighted = row_data['is_highlighted']
            
            for col_idx, value in enumerate(values):
                item = QTableWidgetItem(str(value))
                
                # Apply formatting based on row type and highlighting
                if row_data['type'] == 'location_header':
                    # Location header row styling (merged across all columns)
                    header_color = "#E0E0E0"  # Default
                    if (self.preview_service and 
                        self.preview_service.customization_service):
                        header_color = self.preview_service.customization_service.get_header_fill_color()
                    
                    item.setBackground(QBrush(QColor(header_color)))
                    
                    # Use font settings from customization service
                    font_family = "Arial"  # Default
                    font_size = 10  # Default
                    if (self.preview_service and 
                        self.preview_service.customization_service):
                        font_family = self.preview_service.customization_service.get_font_family()
                        font_size = self.preview_service.customization_service.get_font_size()
                    
                    item.setFont(QFont(font_family, font_size, QFont.Bold))
                    item.setTextAlignment(Qt.AlignCenter)
                    
                    # If this is the first column (contains the location ID), merge with all other columns
                    if col_idx == 0:
                        # Merge this cell with all columns in this row
                        self.preview_table.setSpan(row_idx, 0, 1, total_columns)
                elif row_data['type'] == 'header':
                    # Date header row styling
                    header_color = "#E0E0E0"  # Default
                    if (self.preview_service and 
                        self.preview_service.customization_service):
                        header_color = self.preview_service.customization_service.get_header_fill_color()
                    
                    item.setBackground(QBrush(QColor(header_color)))
                    
                    # Use font settings from customization service
                    font_family = "Arial"  # Default
                    font_size = 10  # Default
                    if (self.preview_service and 
                        self.preview_service.customization_service):
                        font_family = self.preview_service.customization_service.get_font_family()
                        font_size = self.preview_service.customization_service.get_font_size()
                    
                    item.setFont(QFont(font_family, font_size, QFont.Bold))
                    item.setTextAlignment(Qt.AlignCenter)
                else:
                    # Analyte row styling
                    item.setBackground(QBrush(QColor("#FFFFFF")))  # White background for analyte rows
                    
                    # Use font settings from customization service
                    font_family = "Arial"  # Default
                    font_size = 10  # Default
                    if (self.preview_service and 
                        self.preview_service.customization_service):
                        font_family = self.preview_service.customization_service.get_font_family()
                        font_size = self.preview_service.customization_service.get_font_size()
                    
                    item.setFont(QFont(font_family, font_size))
                    
                    if col_idx == 0:
                        # Analyte name column - check customization setting
                        if (self.preview_service and 
                            self.preview_service.customization_service and 
                            self.preview_service.customization_service.get_center_analyte_names()):
                            # Center analyte names if setting is enabled
                            item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
                        else:
                            # Default left alignment
                            item.setTextAlignment(Qt.AlignLeft | Qt.AlignVCenter)
                    else:
                        # Value columns
                        item.setTextAlignment(Qt.AlignCenter | Qt.AlignVCenter)
                        
                        # Apply highlighting if needed
                        if col_idx < len(is_highlighted) and is_highlighted[col_idx]:
                            exceedance_color = "#999999"  # Default
                            if (self.preview_service and 
                                self.preview_service.customization_service):
                                exceedance_color = self.preview_service.customization_service.get_exceedance_fill_color()
                            
                            item.setBackground(QBrush(QColor(exceedance_color)))
                            item.setFont(QFont(font_family, font_size, QFont.Bold))
                
                self.preview_table.setItem(row_idx, col_idx, item)
        
        # Auto-resize columns
        self.preview_table.resizeColumnsToContents()
        
        # Set minimum column width
        for col in range(self.preview_table.columnCount()):
            if self.preview_table.columnWidth(col) < 80:
                self.preview_table.setColumnWidth(col, 80)
    
    def update_preview(self, selected_locations, selected_analytes, selected_dates):
        """
        Update the preview with new selection data.
        
        Args:
            selected_locations: List of selected location IDs
            selected_analytes: List of selected analyte names
            selected_dates: List of selected date strings
        """
        if not self.preview_service:
            self._show_empty_state()
            return
        
        try:
            # Generate preview data
            self.preview_data = self.preview_service.generate_preview_data(
                selected_locations, selected_analytes, selected_dates
            )
            
            # Reset to first preview
            self.current_preview_index = 0
            
            # Update display
            self._update_preview_display()
            
            # Emit signal
            self.preview_updated.emit()
            
        except Exception as e:
            print(f"Error updating preview: {e}")
            self._show_empty_state()
    
    def set_preview_service(self, preview_service: PreviewService):
        """
        Set the preview service for this panel.
        
        Args:
            preview_service: PreviewService instance
        """
        self.preview_service = preview_service 