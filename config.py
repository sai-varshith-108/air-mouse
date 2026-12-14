# AIR MOUSE CONFIGURATION

DEFAULT_SETTINGS = {
    "smoothening": 7,
    "pinch_threshold": 0.06,
    "release_threshold": 0.09,
    "scroll_interval": 0.08,
    "scroll_step": 16,
    "tracking_margin": 100
}

# Live settings used by the application
SETTINGS = DEFAULT_SETTINGS.copy()


def reset_defaults():
    """Restore all settings to their original values."""
    SETTINGS.update(DEFAULT_SETTINGS)
