"""
Main Window Module

Contains the main application window and layout for the Tag Generator GUI.
"""

from PyQt5.QtWidgets import (QMainWindow, QWidget, QVBoxLayout, QHBoxLayout, 
                             QSplitter, QMessageBox, QLabel, QPushButton, QFrame)
from PyQt5.QtCore import Qt, QThread, pyqtSignal, QTimer
from PyQt5.QtGui import QFont, QPixmap, QIcon
import os
from .widgets import FileSelector, LocationPanel, AnalytePanel, DatePanel, CustomizationWidget, ControlButtons
from ..logic.parser import ExcelParser
from ..logic.tag_generator import TagGenerator
from ..logic.exporter import ExcelExporter
from ..logic.customization_service import CustomizationService


class FileLoaderThread(QThread):
    """Thread for loading and parsing Excel files asynchronously."""
    
    file_loaded = pyqtSignal(bool, str)  # success, file_path
    parsing_progress = pyqtSignal(str)  # progress message
    
    def __init__(self, file_path):
        super().__init__()
        self.file_path = file_path
        self.parser = ExcelParser()
    
    def run(self):
        """Load and parse the file in background thread."""
        try:
            self.parsing_progress.emit("Loading file...")
            if self.parser.load_file(self.file_path):
                self.parsing_progress.emit("File loaded successfully")
                self.file_loaded.emit(True, self.file_path)
            else:
                self.parsing_progress.emit("Failed to load file")
                self.file_loaded.emit(False, self.file_path)
        except Exception as e:
            self.parsing_progress.emit(f"Error: {str(e)}")
            self.file_loaded.emit(False, self.file_path)


class MainWindow(QMainWindow):
    """
    Main application window for the Tag Generator.
    
    Contains the file selector, location panel, analyte panel, date panel,
    and control buttons arranged in a user-friendly layout.
    """
    
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Tag Generator")
        self.setGeometry(100, 100, 1400, 900)
        
        # Set window icon
        icon_path = os.path.join(os.path.dirname(os.path.dirname(os.path.dirname(__file__))), "src", "images", "tag_icon.ico")
        if os.path.exists(icon_path):
            self.setWindowIcon(QIcon(icon_path))
        
        # Initialize parser, tag generator, and customization service
        self.parser = ExcelParser()
        self.customization_service = CustomizationService()
        self.tag_generator = TagGenerator(self.parser, self.customization_service)
        self.exporter = ExcelExporter(self.customization_service)
        self.file_loader_thread = None
        self.generated_tags = []  # Store generated tags for export
        
        # Debounce timer for location changes
        self.location_debounce_timer = QTimer()
        self.location_debounce_timer.setSingleShot(True)
        self.location_debounce_timer.timeout.connect(self._process_location_changes)
        self.pending_location_changes = None
        
        # Initialize GUI components
        self._setup_ui()
        self._connect_signals()
        
        # Set initial state
        self._update_button_states()
    
    def _setup_ui(self):
        """Set up the user interface layout."""
        # Create central widget
        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        
        # Main layout
        main_layout = QVBoxLayout(central_widget)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)
        
        # Header section
        self._setup_header(main_layout)
        
        # File selector
        self.file_selector = FileSelector()
        main_layout.addWidget(self.file_selector)
        
        # Three-column layout for panels
        self._setup_three_column_layout(main_layout)
        
        # Control buttons and status
        self._setup_control_section(main_layout)
        
        # Set window properties
        self.setMinimumSize(1000, 600)
        
        # Apply styling
        self._apply_styling()
    
    def _setup_header(self, main_layout):
        """Set up the header section with title and mode selection."""
        # Create horizontal layout for image and title
        header_layout = QHBoxLayout()
        header_layout.setSpacing(15)
        header_layout.setAlignment(Qt.AlignLeft)
        
        # Load and display the EA.png image
        image_path = os.path.join(os.path.dirname(__file__), '..', 'images', 'EA.png')
        if os.path.exists(image_path):
            image_label = QLabel()
            pixmap = QPixmap(image_path)
            # Scale the image to a reasonable size (e.g., 60x60 pixels)
            scaled_pixmap = pixmap.scaled(60, 60, Qt.KeepAspectRatio, Qt.SmoothTransformation)
            image_label.setPixmap(scaled_pixmap)
            image_label.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
            header_layout.addWidget(image_label)
        
        # Main title
        title_label = QLabel("Tag Generator")
        title_font = QFont()
        title_font.setPointSize(18)
        title_font.setBold(True)
        title_label.setFont(title_font)
        title_label.setAlignment(Qt.AlignLeft | Qt.AlignVCenter)
        header_layout.addWidget(title_label)
        
        # Add some stretch to push everything to the left
        header_layout.addStretch()
        
        main_layout.addLayout(header_layout)
    
    def _setup_three_column_layout(self, main_layout):
        """Set up the three-column layout for location, analyte, and date panels."""
        # Create horizontal layout for three columns
        columns_layout = QHBoxLayout()
        columns_layout.setSpacing(20)
        
        # Left column - Locations
        self.location_panel = LocationPanel()
        columns_layout.addWidget(self.location_panel, 1)  # Equal stretch factor
        
        # Middle column - Analytes
        self.analyte_panel = AnalytePanel()
        columns_layout.addWidget(self.analyte_panel, 1)  # Equal stretch factor
        
        # Right column - Sampling Dates
        self.date_panel = DatePanel()
        columns_layout.addWidget(self.date_panel, 1)  # Equal stretch factor
        
        main_layout.addLayout(columns_layout, 1)  # Give columns 1/2 of the space
        
        # Add customization panel below the three columns with proper alignment
        customization_layout = QHBoxLayout()
        customization_layout.setSpacing(20)  # Match the spacing of the panels above
        
        # Add the customization widget with proper margins to align with the panels above
        self.customization_widget = CustomizationWidget(self.customization_service, self.parser)
        customization_layout.addWidget(self.customization_widget, 1)  # Give customization widget full width
        
        main_layout.addLayout(customization_layout, 1)  # Give customization panel 1/2 of the space
    
    def _setup_control_section(self, main_layout):
        """Set up the control buttons and status section."""
        # Control buttons
        self.control_buttons = ControlButtons()
        main_layout.addWidget(self.control_buttons)
        
        # Status section with progress indicator
        status_layout = QHBoxLayout()
        
        # Status label
        self.status_label = QLabel("Ready to load file")
        self.status_label.setAlignment(Qt.AlignLeft)
        self.status_label.setStyleSheet("color: #666; font-size: 12px;")
        status_layout.addWidget(self.status_label)
        
        # Progress indicator (hidden by default)
        self.progress_label = QLabel("")
        self.progress_label.setAlignment(Qt.AlignRight)
        self.progress_label.setStyleSheet("color: #007acc; font-size: 12px; font-weight: bold;")
        status_layout.addWidget(self.progress_label)
        
        main_layout.addLayout(status_layout)
    
    def _apply_styling(self):
        """Apply overall styling to the window."""
        self.setStyleSheet("""
            QMainWindow {
                background-color: white;
            }
            QLabel {
                color: #333;
            }
        """)
    
    def _connect_signals(self):
        """Connect GUI component signals to their handlers."""
        # File selection
        self.file_selector.file_selected.connect(self._on_file_selected)
        
        # Location selection
        self.location_panel.locations_changed.connect(self._on_locations_changed)
        
        # Analyte selection
        self.analyte_panel.analytes_changed.connect(self._on_analytes_changed)
        
        # Date selection
        self.date_panel.dates_changed.connect(self._on_dates_changed)
        
        # Customization widget
        self.customization_widget.customization_changed.connect(self._on_customization_changed)
        
        # Control buttons
        self.control_buttons.save_tags_clicked.connect(self._on_save_tags)
        self.control_buttons.export_excel_clicked.connect(self._on_export_excel)
    
    def _on_file_selected(self, file_path):
        """Handle file selection with asynchronous loading."""
        print(f"File selected: {file_path}")
        
        # Immediately update UI to show file is being processed
        self.status_label.setText("0 Tags Saved")
        self.progress_label.setText("⏳ Loading file...")
        self.progress_label.setStyleSheet("color: #007acc; font-size: 12px; font-weight: bold;")
        
        # Start asynchronous file loading
        self._load_file_async(file_path)
    
    def _load_file_async(self, file_path):
        """Load file asynchronously in a background thread."""
        # Clean up any existing thread
        if self.file_loader_thread and self.file_loader_thread.isRunning():
            self.file_loader_thread.quit()
            self.file_loader_thread.wait()
        
        # Create and start new loading thread
        self.file_loader_thread = FileLoaderThread(file_path)
        self.file_loader_thread.file_loaded.connect(self._on_file_loaded)
        self.file_loader_thread.parsing_progress.connect(self._on_parsing_progress)
        self.file_loader_thread.finished.connect(self._on_loading_finished)
        
        self.file_loader_thread.start()
    
    def _on_file_loaded(self, success, file_path):
        """Handle file loading completion."""
        if success:
            # Copy parsed data from thread to main parser
            self.parser = self.file_loader_thread.parser
            
            # Update tag generator with new parser and customization service
            self.tag_generator = TagGenerator(self.parser, self.customization_service)
            
            # Set parser in customization widget for preview functionality
            self.customization_widget.set_parser(self.parser)
            
            # Immediately update UI panels
            self._populate_location_panel()
            self._populate_analyte_panel()
            
            # Clear date panel - it will be populated when locations are selected
            self.date_panel.update_dates({})
            
            # Update button states
            self._update_button_states()
            
            self.progress_label.setText("✅ File loaded successfully")
            self.progress_label.setStyleSheet("color: #28a745; font-size: 12px; font-weight: bold;")
            print("File loaded successfully")
        else:
            self.progress_label.setText("❌ Failed to load file")
            self.progress_label.setStyleSheet("color: #dc3545; font-size: 12px; font-weight: bold;")
            print("Failed to load file")
            # Show error message to user
            QMessageBox.critical(self, "Error", "Failed to load the selected file. Please check the file format.")
    
    def _on_parsing_progress(self, message):
        """Handle parsing progress updates."""
        self.progress_label.setText(f"⏳ {message}")
        self.progress_label.setStyleSheet("color: #007acc; font-size: 12px; font-weight: bold;")
        print(f"Parsing: {message}")
    
    def _on_loading_finished(self):
        """Handle loading thread completion."""
        # Clean up thread
        if self.file_loader_thread:
            self.file_loader_thread.deleteLater()
            self.file_loader_thread = None
    
    def _on_locations_changed(self, selected_locations):
        """Handle location selection changes with debouncing."""
        print(f"Locations changed: {selected_locations}")
        
        # Store the pending changes and restart the debounce timer
        self.pending_location_changes = selected_locations
        self.location_debounce_timer.start(300)  # 300ms debounce delay
    
    def _process_location_changes(self):
        """Process location changes after debounce delay."""
        if self.pending_location_changes is None:
            return
            
        selected_locations = self.pending_location_changes
        self.pending_location_changes = None
        
        # Show loading status
        self._show_location_loading_status(len(selected_locations))
        
        # Update date panel with available dates for selected locations
        if selected_locations:
            # Get dates for all selected locations in batch
            location_dates = {}
            for location_id in selected_locations:
                dates = self.parser.get_dates_by_location(location_id)
                location_dates[location_id] = dates
            
            # Update the date panel
            self.date_panel.update_dates(location_dates)
            
            print(f"Updated date panel with dates for {len(selected_locations)} locations")
        else:
            # Clear date panel if no locations are selected
            self.date_panel.update_dates({})
            print("Cleared date panel - no locations selected")
        
        # Clear loading status
        self._clear_location_loading_status()
        
        # Update preview
        self._update_preview()
        
        # Update button states
        self._update_button_states()
    
    def _show_location_loading_status(self, location_count):
        """Show loading status for location changes."""
        if location_count > 0:
            self.progress_label.setText(f"⏳ Updating dates for {location_count} locations...")
            self.progress_label.setStyleSheet("color: #007acc; font-size: 12px; font-weight: bold;")
        else:
            self.progress_label.setText("⏳ Clearing date selections...")
            self.progress_label.setStyleSheet("color: #007acc; font-size: 12px; font-weight: bold;")
    
    def _clear_location_loading_status(self):
        """Clear the loading status."""
        self.progress_label.setText("")
        self.progress_label.setStyleSheet("color: #007acc; font-size: 12px; font-weight: bold;")
    
    def _on_analytes_changed(self, selected_analytes):
        """Handle analyte selection changes."""
        print(f"Analytes changed: {selected_analytes}")
        # Update customization panel with selected analytes
        self.customization_widget.update_selected_analytes(selected_analytes)
        # Update preview
        self._update_preview()
        self._update_button_states()
    
    def _on_dates_changed(self, selected_dates):
        """Handle date selection changes."""
        print(f"Dates changed: {selected_dates}")
        # Update preview
        self._update_preview()
        self._update_button_states()
    
    def _on_customization_changed(self):
        """Handle customization settings changes."""
        print("Customization settings changed")
        # Update preview when customization changes
        self._update_preview()
    
    def _on_save_tags(self):
        """Handle Save Tags button click."""
        print("Save Tags clicked")
        
        # Get current selections
        selected_locations = self.location_panel.get_selected_locations()
        selected_analytes = self.analyte_panel.get_selected_analytes()
        selected_dates = self.date_panel.get_selected_dates()
        
        # Show progress
        self.progress_label.setText("⏳ Generating tags...")
        self.progress_label.setStyleSheet("color: #007acc; font-size: 12px; font-weight: bold;")
        
        try:
            # Generate tags
            self.generated_tags = self.tag_generator.generate_tags(
                selected_locations, selected_analytes, selected_dates
            )
            
            # Update status
            tag_count = len(self.generated_tags)
            self.status_label.setText(f"{tag_count} Tags Saved")
            self.progress_label.setText("✅ Tags generated successfully")
            self.progress_label.setStyleSheet("color: #28a745; font-size: 12px; font-weight: bold;")
            
            # Enable export button
            self.control_buttons.enable_export_button(True)
            
            print(f"Generated {tag_count} tags")
            
        except Exception as e:
            # Show error
            self.progress_label.setText("❌ Error generating tags")
            self.progress_label.setStyleSheet("color: #dc3545; font-size: 12px; font-weight: bold;")
            print(f"Error generating tags: {e}")
            QMessageBox.critical(self, "Error", f"Failed to generate tags: {str(e)}")
    
    def _on_export_excel(self):
        """Handle Export to Excel button click."""
        print("Export to Excel clicked")
        
        if not self.generated_tags:
            QMessageBox.warning(self, "Warning", "No tags to export. Please generate tags first.")
            return
        
        # Open file dialog for save location
        from PyQt5.QtWidgets import QFileDialog
        file_path, _ = QFileDialog.getSaveFileName(
            self,
            "Save Tags to Excel",
            "",
            "Excel Files (*.xlsx);;All Files (*)"
        )
        
        if file_path:
            # Show progress
            self.progress_label.setText("⏳ Exporting to Excel...")
            self.progress_label.setStyleSheet("color: #007acc; font-size: 12px; font-weight: bold;")
            
            try:
                # Export tags to Excel
                success = self.exporter.export_tags(self.generated_tags, file_path)
                
                if success:
                    self.progress_label.setText("✅ Export completed successfully")
                    self.progress_label.setStyleSheet("color: #28a745; font-size: 12px; font-weight: bold;")
                    QMessageBox.information(self, "Success", f"Tags exported successfully to:\n{file_path}")
                else:
                    self.progress_label.setText("❌ Export failed")
                    self.progress_label.setStyleSheet("color: #dc3545; font-size: 12px; font-weight: bold;")
                    QMessageBox.critical(self, "Error", "Failed to export tags to Excel.")
                    
            except Exception as e:
                self.progress_label.setText("❌ Export failed")
                self.progress_label.setStyleSheet("color: #dc3545; font-size: 12px; font-weight: bold;")
                print(f"Error exporting to Excel: {e}")
                QMessageBox.critical(self, "Error", f"Failed to export tags: {str(e)}")
    
    def _populate_location_panel(self):
        """Populate the location panel with parsed location data."""
        # Get locations from parser
        locations = self.parser.get_locations()
        
        # Update the location panel
        self.location_panel.update_locations(locations)
        
        print(f"Populated location panel with {len(locations)} locations: {locations}")
    
    def _populate_analyte_panel(self):
        """Populate the analyte panel with parsed category and analyte data."""
        # Get categories from parser
        categories = self.parser.get_categories()
        
        # Update the analyte panel
        self.analyte_panel.update_categories(categories)
        
        print(f"Populated analyte panel with {len(categories)} categories")
        for category in categories:
            print(f"  - {category.name}: {len(category.analytes)} analytes")
    
    def _update_button_states(self):
        """Update the enabled state of control buttons."""
        # Enable save button if file is selected and loaded successfully
        has_file = bool(self.file_selector.path_display.text()) and self.parser.data is not None and not self.parser.data.empty
        
        # Get current selections
        selected_locations = self.location_panel.get_selected_locations()
        selected_analytes = self.analyte_panel.get_selected_analytes()
        selected_dates = self.date_panel.get_selected_dates()
        
        # Enable save button if we have file, locations, analytes, and dates selected
        can_save = (has_file and 
                   len(selected_locations) > 0 and 
                   len(selected_analytes) > 0 and 
                   len(selected_dates) > 0)
        
        self.control_buttons.enable_save_button(can_save)
    
    def _update_preview(self):
        """Update the preview panel with current selections."""
        if not self.parser or self.parser.data is None or self.parser.data.empty:
            return
        
        # Get current selections
        selected_locations = self.location_panel.get_selected_locations()
        selected_analytes = self.analyte_panel.get_selected_analytes()
        selected_dates = self.date_panel.get_selected_dates()
        
        # Update preview if we have all selections
        if selected_locations and selected_analytes and selected_dates:
            self.customization_widget.update_preview(selected_locations, selected_analytes, selected_dates)
    
    def _load_sample_data(self):
        """Load sample data for testing the UI layout."""
        # Sample locations
        sample_locations = ["LOC-1", "LOC-2", "LOC-3", "LOC-4"]
        self.location_panel.update_locations(sample_locations)
        
        # Sample categories and analytes
        from ..models.tag import CategoryData, AnalyteData
        sample_categories = [
            CategoryData("Metals", [
                AnalyteData("Lead", "Metals", 0.015),
                AnalyteData("Mercury", "Metals", 0.002),
                AnalyteData("Arsenic", "Metals", 0.010)
            ]),
            CategoryData("Organics", [
                AnalyteData("Benzene", "Organics", 0.005),
                AnalyteData("Toluene", "Organics", 1.0),
                AnalyteData("Xylene", "Organics", 10.0)
            ])
        ]
        self.analyte_panel.update_categories(sample_categories)
        
        # Sample dates by location
        sample_dates = {
            "LOC-1": ["2024-01-15", "2024-02-15", "2024-03-15"],
            "LOC-2": ["2024-01-20", "2024-02-20"],
            "LOC-3": ["2024-01-25", "2024-02-25", "2024-03-25"],
            "LOC-4": ["2024-01-30", "2024-02-30"]
        }
        self.date_panel.update_dates(sample_dates) 