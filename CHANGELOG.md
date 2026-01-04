# Changelog - PyQt6 Zoom Manager

All notable changes to the PyQt6 Zoom Manager will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-01-03

### Added - Initial Release

#### Core Module (`zoom_manager.py`)
- **ZoomManager Class** - Singleton manager for application-wide font scaling
  - Zoom range: 75% to 200% in discrete steps (75%, 85%, 100%, 115%, 130%, 150%, 175%, 200%)
  - Font scaling approach with automatic Qt layout adjustments
  - Signal-based architecture with `zoom_changed` signal
  - Thread-safe singleton pattern with `instance()` class method
  - Settings persistence via QSettings

- **API Methods**:
  - `initialize_base_font(app)` - Capture application's base font size
  - `apply_saved_zoom(app)` - Load and apply saved zoom preference
  - `save_zoom_preference(app)` - Save current zoom to QSettings
  - `zoom_in(app)` - Increase zoom to next level
  - `zoom_out(app)` - Decrease zoom to previous level
  - `reset_zoom(app)` - Reset to 100%
  - `set_zoom_level(app, factor)` - Set specific zoom level
  - `get_current_zoom()` - Get current zoom factor
  - `get_zoom_percentage()` - Get current zoom as percentage

- **Configuration Constants**:
  - `ZOOM_LEVELS` - Discrete zoom level array
  - `DEFAULT_ZOOM` - Default zoom factor (1.0)
  - `MIN_ZOOM` / `MAX_ZOOM` - Range limits (0.75 to 2.0)
  - `MIN_FONT_SIZE` / `MAX_FONT_SIZE` - Font size constraints (8pt to 24pt)
  - `SETTINGS_KEY` - QSettings persistence key ("ui/zoom_level")

- **Generic Implementation**:
  - Reads organization/application names from QApplication instance
  - No hardcoded application-specific settings
  - Drop-in compatible with any PyQt6 application
  - Zero dependencies beyond PyQt6

#### Documentation

- **README.md** - Comprehensive documentation (450 lines)
  - Quick start guide with minimal integration example
  - Complete API reference
  - Multiple integration patterns (View menu, keyboard shortcuts, mouse wheel, slider)
  - Configuration options and customization guide
  - Troubleshooting section with common issues
  - "How It Works" technical explanation
  - QSettings storage location documentation (Windows/macOS/Linux)

- **Example Application** (`example_app.py`)
  - Complete working demonstration application
  - View menu with Zoom In/Out/Reset actions
  - Keyboard shortcuts: Ctrl++, Ctrl+=, Ctrl+-, Ctrl+0
  - Mouse wheel zoom support: Ctrl+Wheel
  - Status bar feedback showing current zoom percentage
  - Settings persistence on application close
  - Demonstrates automatic scaling of:
    - Buttons (various text lengths)
    - Text editors
    - Tables with multiple rows/columns
    - Labels and headings

- **LICENSE** - MIT License for maximum reusability

- **requirements.txt** - Dependency specification
  - PyQt6>=6.0.0 (core requirement)
  - Optional pytest dependencies for testing

- **.gitignore** - Standard Python .gitignore
  - Python bytecode and cache files
  - Virtual environments
  - IDE configuration files
  - OS-specific files
  - Distribution artifacts

#### Features

- **Font-Only Scaling** - Simple approach vs. complex widget-specific scaling
  - ~250 lines of code vs 1000+ for dimension-based approaches
  - Qt layouts automatically adjust to font changes
  - No custom code needed per widget type
  - Maintainable and extensible

- **Persistent Preferences** - Zoom level saved across sessions
  - Uses QSettings for cross-platform compatibility
  - Automatic validation and clamping of stored values
  - Graceful handling of corrupted or missing settings

- **Signal-Based Updates** - Responsive UI architecture
  - `zoom_changed` signal emits on every zoom level change
  - Connect custom handlers for status bar updates, notifications, etc.
  - Supports multiple signal connections for different UI components

- **Automatic Widget Updates** - Immediate visual feedback
  - Iterates all widgets to force font change
  - Ensures existing widgets update without restart
  - Works with dynamically created widgets

- **Cross-Platform** - Works on Windows, macOS, and Linux
  - QSettings automatically uses platform-appropriate storage
  - No platform-specific code or dependencies
  - Tested on Windows 10/11

#### Technical Implementation

- **Singleton Pattern** - Ensures single manager instance
  - Thread-safe instance creation
  - Runtime error if instantiated directly
  - `reset_instance()` method for testing scenarios

- **Base Font Capture** - Accurate scaling calculations
  - Captures application font on first initialization
  - Uses base font as reference for all zoom calculations
  - Prevents cumulative rounding errors

- **Discrete Zoom Levels** - Predictable UI behavior
  - Prevents fractional font sizes
  - Consistent zoom increments
  - Easy to customize via class constants

- **Font Size Clamping** - Usability constraints
  - Minimum 8pt: Below this, text becomes unreadable
  - Maximum 24pt: Above this, UI becomes unwieldy
  - Prevents extreme zoom values from settings corruption

- **QSettings Integration** - Platform-native storage
  - Windows: Registry at HKEY_CURRENT_USER\Software\{OrgName}\{AppName}
  - macOS: ~/Library/Preferences/com.{OrgName}.{AppName}.plist
  - Linux: ~/.config/{OrgName}/{AppName}.conf

### Design Decisions

- **Font Scaling vs. Transform Scaling** - Chose font scaling for simplicity
  - Qt layouts automatically handle size adjustments
  - No need for custom per-widget scaling code
  - Compatible with standard Qt widgets
  - Smaller codebase and easier maintenance

- **Discrete Levels vs. Continuous** - Chose discrete zoom levels
  - Prevents fractional font sizes (e.g., 10.73pt)
  - More predictable UI behavior
  - Easier to display in UI (dropdown, slider with ticks)
  - Matches common zoom implementations (browsers, editors)

- **Singleton Pattern** - Application-wide consistency
  - Ensures single source of truth for zoom level
  - Simplifies access from multiple components
  - Prevents conflicting zoom states

- **Signal-Based Updates** - Decoupled architecture
  - Widgets can react to zoom changes independently
  - No tight coupling to specific UI components
  - Easy to extend with custom zoom-aware behavior

### Use Cases

- **Accessibility** - Improved readability for users with visual impairments
- **High-DPI Displays** - Fine-tune scaling on 4K monitors
- **Presentation Mode** - Increase text size for demos and presentations
- **Multi-User Systems** - Different zoom preferences per user
- **Desktop/Laptop Switching** - Adjust for different screen sizes

### Known Limitations

- **Fixed-Size Elements** - Icons and custom-drawn elements don't scale
  - Connect to `zoom_changed` signal for custom scaling logic
  - Use vector graphics (SVG) instead of raster images where possible

- **Hardcoded Dimensions** - Fixed pixel values in stylesheets won't scale
  - Use em/pt units in stylesheets when possible
  - Avoid `setFixedSize()`, use `setMinimumSize()` instead

- **Third-Party Widgets** - Some custom widgets may not respect font changes
  - Test with specific widget libraries
  - May require custom integration code

### Origin

Originally developed for the HSTL Photo Framework project as a user-requested accessibility feature. Extracted and generalized for reuse in other PyQt6 applications.

### Credits

- Created with [Claude Code](https://claude.com/claude-code)
- Developed by HSTL Photo Framework Contributors
- Released under MIT License

---

## Future Versions

### Planned for 1.1.0
- Optional icon scaling support
- Zoom level presets (e.g., "Small", "Medium", "Large")
- Zoom animation transitions
- Export/import zoom preferences
- Additional customization options

### Planned for 2.0.0
- Alternative scaling modes (transform-based, DPI-based)
- Per-widget zoom overrides
- Zoom groups (different zoom for different UI sections)
- Advanced layout adjustment hooks
- Plugin architecture for custom scaling logic

---

## Contributing

Contributions welcome! Please:
1. Keep the module simple and focused (single file)
2. Maintain backward compatibility
3. Add tests for new features
4. Update documentation

## Version History

- **1.0.0** (2026-01-03) - Initial public release
