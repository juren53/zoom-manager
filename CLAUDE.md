# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

Zoom Manager is a lightweight, single-file reusable module that adds zoom/font scaling functionality to any PyQt6 application. It is a shared utility — consumed by other projects by copying `zoom_manager.py` into their source tree. Current version: v1.0.0.

The entire module is `zoom_manager.py`. There is no package, no build step, and no installer.

## Usage Pattern

```python
from zoom_manager import ZoomManager

# In app startup (before window.show())
zoom_mgr = ZoomManager.instance()
zoom_mgr.initialize_base_font(app)
zoom_mgr.apply_saved_zoom(app)

# Connect to zoom changes (optional)
zoom_mgr.zoom_changed.connect(lambda f: status_bar.showMessage(f"Zoom: {int(f*100)}%"))

# Wire to menu/keyboard actions
zoom_mgr.zoom_in(app)    # Ctrl++
zoom_mgr.zoom_out(app)   # Ctrl+-
zoom_mgr.reset_zoom(app) # Ctrl+0

# Save preference on exit
zoom_mgr.save_zoom_preference(app)
```

Persistence is via `QSettings` — requires `app.setOrganizationName()` and `app.setApplicationName()` to be called before `apply_saved_zoom()`.

## API Summary

| Method | Purpose |
|--------|---------|
| `ZoomManager.instance()` | Get/create the singleton |
| `initialize_base_font(app)` | Capture default font size — call once at startup |
| `apply_saved_zoom(app)` | Load and apply persisted zoom level |
| `save_zoom_preference(app)` | Persist current zoom to QSettings |
| `zoom_in(app)` | Step up to next zoom level |
| `zoom_out(app)` | Step down to previous zoom level |
| `reset_zoom(app)` | Return to 100% |
| `set_zoom_level(app, factor)` | Set absolute zoom (0.75–2.0) |
| `get_current_zoom()` | Returns current factor (float) |
| `get_zoom_percentage()` | Returns current zoom as int (75, 100, etc.) |

**Signal:** `zoom_changed(float)` — emitted whenever zoom changes.

**Zoom levels:** 75%, 85%, 100%, 115%, 130%, 150%, 175%, 200%

## Critical Project Rules

### Timezone Convention
**ALL timestamps MUST use Central Time USA (CST/CDT), NEVER UTC.**

### Version Numbering
- Format: `v1.X.Y`
- Update version in: `zoom_manager.py` (module docstring), `README.md`, `CHANGELOG.md`

## Files

```
zoom-manager/
├── zoom_manager.py     # The module — this is the deliverable
├── example_app.py      # Integration demo
├── requirements.txt    # PyQt6 only
├── Project_Rules.md    # Timezone/version rules
├── CHANGELOG.md
└── README.md
```

## Development Notes

- `ZoomManager.reset_instance()` exists for test teardown only — never call in production code.
- Font scaling works by setting `app.setFont()` and propagating to all widgets. This is application-wide; per-widget overrides will be overwritten on zoom change.
- To integrate into a new project: copy `zoom_manager.py` into the project's source directory.
