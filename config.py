"""
Configuration settings for the Disease Tracking Dashboard
"""

# WHO API Configuration
WHO_API_BASE = "https://ghoapi.azureedge.net/api"

# African Countries (ISO3 codes)
AFRICAN_COUNTRIES = {
    'DZA': 'Algeria', 'AGO': 'Angola', 'BEN': 'Benin', 'BWA': 'Botswana',
    'BFA': 'Burkina Faso', 'BDI': 'Burundi', 'CMR': 'Cameroon', 'CPV': 'Cape Verde',
    'CAF': 'Central African Republic', 'TCD': 'Chad', 'COM': 'Comoros', 'COG': 'Congo',
    'COD': 'Democratic Republic of Congo', 'CIV': "Côte d'Ivoire", 'DJI': 'Djibouti',
    'EGY': 'Egypt', 'GNQ': 'Equatorial Guinea', 'ERI': 'Eritrea', 'ETH': 'Ethiopia',
    'GAB': 'Gabon', 'GMB': 'Gambia', 'GHA': 'Ghana', 'GIN': 'Guinea',
    'GNB': 'Guinea-Bissau', 'KEN': 'Kenya', 'LSO': 'Lesotho', 'LBR': 'Liberia',
    'LBY': 'Libya', 'MDG': 'Madagascar', 'MWI': 'Malawi', 'MLI': 'Mali',
    'MRT': 'Mauritania', 'MUS': 'Mauritius', 'MAR': 'Morocco', 'MOZ': 'Mozambique',
    'NAM': 'Namibia', 'NER': 'Niger', 'NGA': 'Nigeria', 'RWA': 'Rwanda',
    'STP': 'São Tomé and Príncipe', 'SEN': 'Senegal', 'SYC': 'Seychelles',
    'SLE': 'Sierra Leone', 'SOM': 'Somalia', 'ZAF': 'South Africa', 'SSD': 'South Sudan',
    'SDN': 'Sudan', 'SWZ': 'Swaziland', 'TZA': 'Tanzania', 'TGO': 'Togo',
    'TUN': 'Tunisia', 'UGA': 'Uganda', 'ZMB': 'Zambia', 'ZWE': 'Zimbabwe'
}

# Disease Indicators (WHO GHO codes)
DISEASE_INDICATORS = {
    'Malaria': {
        'code': 'MALARIA_EST_CASES',
        'description': 'Estimated number of malaria cases',
        'color_scheme': 'YlOrRd'
    },
    'HIV/AIDS': {
        'code': 'HIV_0000000001',
        'description': 'People living with HIV',
        'color_scheme': 'Reds'
    },
    'Tuberculosis': {
        'code': 'TB_e_inc_100k',
        'description': 'Tuberculosis incidence per 100,000 population',
        'color_scheme': 'Oranges'
    },
    'COVID-19': {
        'code': 'cases',
        'description': 'COVID-19 confirmed cases',
        'color_scheme': 'Purples'
    }
}

# Color Schemes (Hopeful and Approachable)
COLORS = {
    'primary': '#4CAF50',      # Green (hope, growth)
    'secondary': '#2196F3',    # Blue (trust, calm)
    'accent': '#FF9800',       # Orange (energy, optimism)
    'danger': '#F44336',       # Red (alert, awareness)
    'success': '#8BC34A',      # Light green (positive)
    'info': '#00BCD4',         # Cyan (information)
    'warning': '#FFC107',      # Amber (caution)
    'background': '#F5F7FA',   # Light gray (clean)
    'text': '#263238',         # Dark gray (readable)
    'light_text': '#607D8B'    # Medium gray (secondary text)
}

# Gradient Backgrounds
GRADIENTS = {
    'primary': 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)',
    'success': 'linear-gradient(135deg, #11998e 0%, #38ef7d 100%)',
    'info': 'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)',
    'warm': 'linear-gradient(135deg, #fa709a 0%, #fee140 100%)',
}

# Time Period Options
TIME_PERIODS = ['Daily', 'Monthly', 'Yearly']

# Age Groups for Demographics
AGE_GROUPS = ['0-5', '6-17', '18-45', '46-65', '65+']

# Default Year Range
DEFAULT_START_YEAR = 2015
DEFAULT_END_YEAR = 2024
