"""
Style configuration for Sysco Product Data Analysis Dashboard
Author: Hod Haim
"""

# Color palette (color-blind friendly)
PALETTE = {
    'primary_blue': '#2563EB',
    'success_green': '#10B981', 
    'warning_amber': '#F59E0B',
    'error_red': '#EF4444',
    'grey_600': '#6B7280',
    'grey_400': '#9CA3AF',
    'grey_200': '#E5E7EB',
    'white': '#FFFFFF',
    'black': '#000000'
}

# Typography
FONT_FAMILY = ['Inter', 'Segoe UI', 'Roboto', 'Arial', 'sans-serif']
FONT_WEIGHTS = {
    'title': 600,
    'subtitle': 500,
    'body': 400,
    'caption': 400
}

# Figure dimensions (1920x1080 at 100 DPI = 19.2x10.8 inches)
FIG_SIZE = (19.2, 10.8)
DPI = 300

# Dashboard thresholds
THRESHOLDS = {
    'products_target': 3000,
    'categories_target': 3,
    'products_max': 6000,
    'categories_max': 15
}

# Chart-specific settings
CHART_CONFIG = {
    'gauge': {
        'title_size': 18,
        'number_size': 24,
        'delta_size': 14,
        'tick_size': 12
    },
    'bar': {
        'title_size': 16,
        'label_size': 12,
        'tick_size': 11,
        'value_size': 10
    },
    'pie': {
        'title_size': 16,
        'label_size': 11,
        'legend_size': 10
    }
}

# Layout settings
LAYOUT = {
    'margin': dict(t=100, b=80, l=80, r=80),
    'spacing': {
        'horizontal': 0.15,
        'vertical': 0.12
    },
    'grid_color': PALETTE['grey_200'],
    'background_color': PALETTE['white']
} 