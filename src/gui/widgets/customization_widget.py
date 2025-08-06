"""
Customization Widget

Main widget that orchestrates various customization panels for tag generation.
"""

from PyQt5.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout
from PyQt5.QtCore import Qt, pyqtSignal

from .panels.analyte_name_panel import AnalyteNamePanel
from .panels.tag_format_panel import TagFormatPanel
from .panels.preview_panel import PreviewPanel
from ...logic.customization_service import CustomizationService
from ...logic.preview_service import PreviewService


class CustomizationWidget(QWidget):
    """
    Main widget for tag customization options.
    
    Contains various customization features for the generated tags including
    analyte name customization, tag format options, and output options.
    """
    
    # Signal emitted when customization settings change
    customization_changed = pyqtSignal()
    
    def __init__(self, customization_service: CustomizationService = None, parser=None):
        super().__init__()
        self.customization_service = customization_service or CustomizationService()
        self.parser = parser
        self._setup_ui()
        self._connect_signals()
    
    def _setup_ui(self):
        """Set up the customization widget UI."""
        # Main layout
        layout = QVBoxLayout(self)
        layout.setContentsMargins(0, 0, 0, 0)  # Remove margins to align with panels above
        layout.setSpacing(5)  # Reduced spacing to make widget more compact
        
        # Container widget for all customization sections
        self.container = QWidget()
        self.container_layout = QVBoxLayout(self.container)
        self.container_layout.setContentsMargins(15, 15, 15, 15)
        self.container_layout.setSpacing(20)
        
        # Create horizontal layout for the first row of panels
        first_row_layout = QHBoxLayout()
        first_row_layout.setContentsMargins(0, 0, 0, 0)
        first_row_layout.setSpacing(20)
        first_row_layout.setStretch(0, 1)  # Equal stretch for first panel
        first_row_layout.setStretch(1, 1)  # Equal stretch for second panel
        first_row_layout.setStretch(2, 1)  # Equal stretch for third panel
        
        # Create and add the individual panels
        self.analyte_name_panel = AnalyteNamePanel(self.customization_service)
        first_row_layout.addWidget(self.analyte_name_panel)
        
        self.tag_format_panel = TagFormatPanel()
        first_row_layout.addWidget(self.tag_format_panel)
        
        # Create preview service and panel
        self.preview_service = PreviewService(self.parser, self.customization_service) if self.parser else None
        self.preview_panel = PreviewPanel(self.preview_service)
        first_row_layout.addWidget(self.preview_panel)
        
        # Add the first row to the main container
        self.container_layout.addLayout(first_row_layout)
        
        # Future customization sections can be added here
        # self._setup_additional_sections()
        
        layout.addWidget(self.container, 1)  # Give container all available space
    
    def update_preview(self, selected_locations, selected_analytes, selected_dates):
        """
        Update the preview panel with new selection data.
        
        Args:
            selected_locations: List of selected location IDs
            selected_analytes: List of selected analyte names
            selected_dates: List of selected date strings
        """
        if self.preview_panel:
            self.preview_panel.update_preview(selected_locations, selected_analytes, selected_dates)
    
    def set_parser(self, parser):
        """
        Set the parser for the preview service.
        
        Args:
            parser: ExcelParser instance
        """
        self.parser = parser
        if self.parser:
            self.preview_service = PreviewService(self.parser, self.customization_service)
            self.preview_panel.set_preview_service(self.preview_service)
    
    def _connect_signals(self):
        """Connect signals from child panels."""
        # Connect analyte name panel signals
        self.analyte_name_panel.analyte_mapping_changed.connect(self._on_customization_changed)
        
        # Connect tag format panel signals
        self.tag_format_panel.non_detect_setting_changed.connect(self._on_non_detect_setting_changed)
        self.tag_format_panel.date_format_changed.connect(self._on_date_format_changed)
        self.tag_format_panel.date_header_text_changed.connect(self._on_date_header_text_changed)
        self.tag_format_panel.center_analyte_names_changed.connect(self._on_center_analyte_names_changed)
        self.tag_format_panel.header_fill_color_changed.connect(self._on_header_fill_color_changed)
        self.tag_format_panel.exceedance_fill_color_changed.connect(self._on_exceedance_fill_color_changed)
        self.tag_format_panel.font_family_changed.connect(self._on_font_family_changed)
        self.tag_format_panel.font_size_changed.connect(self._on_font_size_changed)
    
    def _on_customization_changed(self):
        """Handle changes to customization settings."""
        self.customization_changed.emit()
        # Update preview when customization changes
        self._update_preview_if_possible()
    
    def _on_non_detect_setting_changed(self, enabled: bool):
        """Handle changes to the non-detect setting."""
        if self.customization_service:
            self.customization_service.set_show_non_detect_as_nd(enabled)
        self.customization_changed.emit()
        # Update preview when customization changes
        self._update_preview_if_possible()
    
    def _on_date_format_changed(self, date_format: str):
        """Handle changes to the date format setting."""
        if self.customization_service:
            self.customization_service.set_date_format(date_format)
        self.customization_changed.emit()
        # Update preview when customization changes
        self._update_preview_if_possible()
    
    def _on_date_header_text_changed(self, text: str):
        """Handle changes to the date header text setting."""
        if self.customization_service:
            self.customization_service.set_date_header_text(text)
        self.customization_changed.emit()
        # Update preview when customization changes
        self._update_preview_if_possible()
    
    def _on_center_analyte_names_changed(self, enabled: bool):
        """Handle changes to the center analyte names setting."""
        if self.customization_service:
            self.customization_service.set_center_analyte_names(enabled)
        self.customization_changed.emit()
        # Update preview when customization changes
        self._update_preview_if_possible()
    
    def _on_header_fill_color_changed(self, color: str):
        """Handle changes to the header fill color setting."""
        if self.customization_service:
            self.customization_service.set_header_fill_color(color)
        self.customization_changed.emit()
        # Update preview when customization changes
        self._update_preview_if_possible()
    
    def _on_exceedance_fill_color_changed(self, color: str):
        """Handle exceedance fill color change."""
        self.customization_service.set_exceedance_fill_color(color)
        self.customization_changed.emit()
    
    def _on_font_family_changed(self, font_family: str):
        """Handle font family change."""
        self.customization_service.set_font_family(font_family)
        self.customization_changed.emit()
        # Update preview when customization changes
        self._update_preview_if_possible()
        # Refresh preview display to show font changes
        if self.preview_panel:
            self.preview_panel.refresh_display()
    
    def _on_font_size_changed(self, font_size: int):
        """Handle font size change."""
        self.customization_service.set_font_size(font_size)
        self.customization_changed.emit()
        # Update preview when customization changes
        self._update_preview_if_possible()
        # Refresh preview display to show font changes
        if self.preview_panel:
            self.preview_panel.refresh_display()
    
    def _update_preview_if_possible(self):
        """Update preview if we have the necessary data."""
        # This method will be called by the main window when needed
        # We don't have access to current selections here, so we'll rely on
        # the main window to call update_preview with the current selections
        pass
    
    def update_selected_analytes(self, selected_analytes: list):
        """
        Update the analyte name panel with currently selected analytes.
        
        Args:
            selected_analytes: List of selected analyte names
        """
        self.analyte_name_panel.update_selected_analytes(selected_analytes)
    
    def get_customization_settings(self):
        """
        Get current customization settings.
        
        Returns:
            CustomizationSettings: Current customization settings
        """
        return self.customization_service.get_settings()
    
    def apply_customization_settings(self, settings):
        """
        Apply customization settings to all panels.
        
        Args:
            settings: CustomizationSettings object
        """
        self.customization_service.update_settings(settings)
        self.analyte_name_panel.apply_customization_settings(settings)
        self.tag_format_panel.set_non_detect_setting(settings.show_non_detect_as_nd)
        self.tag_format_panel.set_date_format(settings.date_format)
        self.tag_format_panel.set_date_header_text(settings.date_header_text)
        self.tag_format_panel.set_center_analyte_names_setting(settings.center_analyte_names)
        self.tag_format_panel.set_header_fill_color(settings.header_fill_color)
        self.tag_format_panel.set_exceedance_fill_color(settings.exceedance_fill_color)
        self.tag_format_panel.set_font_family(settings.font_family)
        self.tag_format_panel.set_font_size(settings.font_size) 