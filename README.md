# PyQt6 Zoom Manager

A lightweight, reusable module for adding zoom/font scaling functionality to PyQt6 applications.

## Overview

ZoomManager provides application-wide font scaling (75%-200%) with automatic layout adjustments. It's a single-file, zero-dependency (besides PyQt6) solution that can be dropped into any PyQt6 project.

### Features

- ✅ **Simple Integration** - Single file, ~250 lines of code
- ✅ **Automatic Scaling** - Qt layouts automatically adjust to font changes
- ✅ **Persistent Settings** - Zoom level saved via QSettings
- ✅ **Signal-Based** - Emit zoom_changed signal for UI updates
- ✅ **Customizable** - Easy to modify zoom levels and ranges
- ✅ **Well-Documented** - Comprehensive docstrings and examples

### Why Font Scaling?

Font-only scaling is simpler than widget-specific dimension scaling:
- Qt layouts automatically resize buttons, tables, trees, etc. to fit larger text
- No custom code needed per widget type
- ~200 lines vs 1000+ lines for dimension-based approaches
- Maintainable and extensible

## Installation

### Option 1: Copy Single File

Simply copy `zoom_manager.py` to your project:

```bash
cp zoom_manager.py /path/to/your/project/
```

### Option 2: Git Submodule (for tracking updates)

```bash
cd /path/to/your/project
git submodule add https://github.com/yourusername/zoom-manager.git
```

## Quick Start

### Basic Usage

```python
import sys
from PyQt6.QtWidgets import QApplication, QMainWindow
from zoom_manager import ZoomManager

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        # Get zoom manager instance
        self.zoom_manager = ZoomManager.instance()

        # Connect to zoom changes (optional)
        self.zoom_manager.zoom_changed.connect(self._on_zoom_changed)

    def _on_zoom_changed(self, factor: float):
        """Handle zoom level changes."""
        zoom_percent = self.zoom_manager.get_zoom_percentage()
        self.statusBar().showMessage(f"Zoom: {zoom_percent}%", 2000)

def main():
    app = QApplication(sys.argv)

    # IMPORTANT: Set these for QSettings persistence
    app.setOrganizationName("MyCompany")
    app.setApplicationName("MyApp")

    # Initialize zoom manager
    zoom_mgr = ZoomManager.instance()
    zoom_mgr.initialize_base_font(app)
    zoom_mgr.apply_saved_zoom(app)

    # Create and show window
    window = MainWindow()
    window.show()

    sys.exit(app.exec())

if __name__ == '__main__':
    main()
```

### Save Zoom on Exit

```python
class MainWindow(QMainWindow):
    def closeEvent(self, event):
        """Save zoom preference when closing."""
        app = QApplication.instance()
        self.zoom_manager.save_zoom_preference(app)
        event.accept()
```

## Adding UI Controls

### View Menu with Keyboard Shortcuts

```python
from PyQt6.QtGui import QAction
from PyQt6.QtCore import Qt

class MainWindow(QMainWindow):
    def _create_menu_bar(self):
        menubar = self.menuBar()

        # View menu
        view_menu = menubar.addMenu("&View")

        # Zoom In
        zoom_in_action = QAction("Zoom &In", self)
        zoom_in_action.setShortcut("Ctrl++")
        zoom_in_action.triggered.connect(self._zoom_in)
        view_menu.addAction(zoom_in_action)

        # Zoom In alternate (Ctrl+=)
        zoom_in_alt = QAction(self)
        zoom_in_alt.setShortcut("Ctrl+=")
        zoom_in_alt.triggered.connect(self._zoom_in)
        self.addAction(zoom_in_alt)

        # Zoom Out
        zoom_out_action = QAction("Zoom &Out", self)
        zoom_out_action.setShortcut("Ctrl+-")
        zoom_out_action.triggered.connect(self._zoom_out)
        view_menu.addAction(zoom_out_action)

        # Reset Zoom
        view_menu.addSeparator()
        zoom_reset_action = QAction("&Reset Zoom", self)
        zoom_reset_action.setShortcut("Ctrl+0")
        zoom_reset_action.triggered.connect(self._reset_zoom)
        view_menu.addAction(zoom_reset_action)

    def _zoom_in(self):
        app = QApplication.instance()
        self.zoom_manager.zoom_in(app)

    def _zoom_out(self):
        app = QApplication.instance()
        self.zoom_manager.zoom_out(app)

    def _reset_zoom(self):
        app = QApplication.instance()
        self.zoom_manager.reset_zoom(app)
```

### Mouse Wheel Zoom (Ctrl+Wheel)

```python
class MainWindow(QMainWindow):
    def wheelEvent(self, event):
        """Handle mouse wheel events for zoom control."""
        if event.modifiers() & Qt.KeyboardModifier.ControlModifier:
            app = QApplication.instance()
            delta = event.angleDelta().y()

            if delta > 0:
                self.zoom_manager.zoom_in(app)
            elif delta < 0:
                self.zoom_manager.zoom_out(app)

            event.accept()
        else:
            super().wheelEvent(event)
```

### Zoom Slider in Settings Dialog

```python
from PyQt6.QtWidgets import QDialog, QVBoxLayout, QLabel, QSlider

class SettingsDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.zoom_manager = ZoomManager.instance()

        layout = QVBoxLayout(self)

        # Zoom slider
        layout.addWidget(QLabel("Zoom Level:"))

        self.zoom_slider = QSlider(Qt.Orientation.Horizontal)
        self.zoom_slider.setMinimum(0)
        self.zoom_slider.setMaximum(len(ZoomManager.ZOOM_LEVELS) - 1)
        self.zoom_slider.setValue(self._current_zoom_index())
        self.zoom_slider.setTickPosition(QSlider.TickPosition.TicksBelow)
        self.zoom_slider.valueChanged.connect(self._on_slider_changed)
        layout.addWidget(self.zoom_slider)

        self.zoom_label = QLabel()
        self._update_zoom_label()
        layout.addWidget(self.zoom_label)

    def _current_zoom_index(self):
        current = self.zoom_manager.get_current_zoom()
        for i, level in enumerate(ZoomManager.ZOOM_LEVELS):
            if abs(level - current) < 0.01:
                return i
        return 2  # Default to 100%

    def _on_slider_changed(self, index):
        app = QApplication.instance()
        zoom_level = ZoomManager.ZOOM_LEVELS[index]
        self.zoom_manager.set_zoom_level(app, zoom_level)
        self._update_zoom_label()

    def _update_zoom_label(self):
        percent = self.zoom_manager.get_zoom_percentage()
        self.zoom_label.setText(f"{percent}%")
```

## Configuration

### Custom Zoom Levels

Modify the class constants in `zoom_manager.py`:

```python
class ZoomManager(QObject):
    # Custom zoom levels
    ZOOM_LEVELS = [0.5, 0.75, 1.0, 1.25, 1.5, 2.0, 3.0]
    DEFAULT_ZOOM = 1.0
    MIN_ZOOM = 0.5
    MAX_ZOOM = 3.0

    # Custom font size limits
    MIN_FONT_SIZE = 6
    MAX_FONT_SIZE = 32

    # Custom settings key
    SETTINGS_KEY = "appearance/zoom_level"
```

### Organization/Application Names

The zoom manager reads QSettings using your app's organization and application names:

```python
app.setOrganizationName("MyCompany")    # Required
app.setApplicationName("MyApp")         # Required
```

Settings will be stored in:
- **Windows**: Registry at `HKEY_CURRENT_USER\Software\MyCompany\MyApp`
- **macOS**: `~/Library/Preferences/com.MyCompany.MyApp.plist`
- **Linux**: `~/.config/MyCompany/MyApp.conf`

## API Reference

### ZoomManager Class

#### Singleton Access

```python
zoom_mgr = ZoomManager.instance()
```

#### Initialization

```python
zoom_mgr.initialize_base_font(app: QApplication)
zoom_mgr.apply_saved_zoom(app: QApplication)
```

#### Zoom Control

```python
zoom_mgr.zoom_in(app: QApplication)           # Zoom to next level
zoom_mgr.zoom_out(app: QApplication)          # Zoom to previous level
zoom_mgr.reset_zoom(app: QApplication)        # Reset to 100%
zoom_mgr.set_zoom_level(app, factor: float)   # Set specific zoom (0.75-2.0)
```

#### Query Current State

```python
current_factor = zoom_mgr.get_current_zoom()     # Returns float (e.g., 1.5)
current_percent = zoom_mgr.get_zoom_percentage() # Returns int (e.g., 150)
```

#### Persistence

```python
zoom_mgr.save_zoom_preference(app: QApplication)  # Save to QSettings
```

#### Signals

```python
zoom_mgr.zoom_changed.connect(callback)  # Emits: float (zoom factor)
```

### Constants

```python
ZoomManager.ZOOM_LEVELS      # List of discrete zoom levels
ZoomManager.DEFAULT_ZOOM     # Default zoom factor (1.0)
ZoomManager.MIN_ZOOM         # Minimum zoom factor (0.75)
ZoomManager.MAX_ZOOM         # Maximum zoom factor (2.0)
ZoomManager.MIN_FONT_SIZE    # Minimum font size in points (8)
ZoomManager.MAX_FONT_SIZE    # Maximum font size in points (24)
ZoomManager.SETTINGS_KEY     # QSettings key ("ui/zoom_level")
```

## How It Works

### Font Scaling Approach

1. **Capture Base Font**: On startup, capture the application's default font size
2. **Calculate Scaled Size**: Multiply base font size by zoom factor (e.g., 10pt × 1.5 = 15pt)
3. **Apply Globally**: Set new font on QApplication
4. **Update Widgets**: Explicitly set font on all existing widgets
5. **Qt Does the Rest**: Qt layouts automatically adjust widget sizes to fit larger text

### What Gets Scaled Automatically

- All text elements (buttons, labels, tables, trees, menus, logs)
- Button sizes (expand to fit text)
- Table row heights (expand for taller text)
- Tree item heights (expand for taller text)
- Layout spacing (proportional to font metrics)

### What Doesn't Scale

- Fixed-size icons
- Custom-drawn elements with hardcoded dimensions
- Fixed pixel values in stylesheets
- Progress bar sizes (unless custom coded)

For these elements, you can connect to the `zoom_changed` signal and implement custom scaling.

## Complete Example

See `example_app.py` for a full working example with:
- View menu with zoom actions
- Keyboard shortcuts (Ctrl+Plus/Minus/0)
- Mouse wheel zoom (Ctrl+Wheel)
- Status bar feedback
- Settings persistence

## Testing

```python
import pytest
from PyQt6.QtWidgets import QApplication
from zoom_manager import ZoomManager

def test_singleton_pattern():
    ZoomManager.reset_instance()
    zm1 = ZoomManager.instance()
    zm2 = ZoomManager.instance()
    assert zm1 is zm2

def test_zoom_in(qtbot):
    app = QApplication.instance()
    app.setOrganizationName("Test")
    app.setApplicationName("ZoomTest")

    ZoomManager.reset_instance()
    zm = ZoomManager.instance()
    zm.initialize_base_font(app)
    zm.set_zoom_level(app, 1.0)

    zm.zoom_in(app)
    assert zm.get_current_zoom() == 1.15

def test_zoom_clamps_at_max(qtbot):
    app = QApplication.instance()
    ZoomManager.reset_instance()
    zm = ZoomManager.instance()

    zm.set_zoom_level(app, 2.0)
    zm.zoom_in(app)
    assert zm.get_current_zoom() == 2.0
```

## Troubleshooting

### Zoom doesn't persist between sessions

Make sure you've set organization and application names:

```python
app.setOrganizationName("MyCompany")
app.setApplicationName("MyApp")
```

And call `save_zoom_preference()` on exit:

```python
def closeEvent(self, event):
    app = QApplication.instance()
    self.zoom_manager.save_zoom_preference(app)
    event.accept()
```

### Font changes but widgets don't resize

This usually happens if you're using fixed sizes. Replace:

```python
widget.setFixedSize(400, 300)  # Bad - won't scale
```

With:

```python
widget.setMinimumSize(400, 300)  # Good - can grow
```

### Some text doesn't scale

If you're setting fonts explicitly on widgets, they won't scale. Instead:

```python
# Bad - overrides app font
label.setFont(QFont("Arial", 12))

# Good - uses app font
label.setText("Hello")
```

## License

MIT License - feel free to use in any project.

## Credits

Created with [Claude Code](https://claude.com/claude-code)

Originally developed for the HSTL Photo Framework project.

## Contributing

Contributions welcome! This is a single-file module, so keep it simple and focused.

## Changelog

### 1.0.0 (2026-01-03)
- Initial release
- Font scaling from 75% to 200%
- QSettings persistence
- Signal-based architecture
- Fully reusable across projects
