"""
Global constants for FinGuard AI
"""

# Threat categories for classification
THREAT_CATEGORIES = [
    "mobile money fraud",
    "telebirr scam",
    "black market forex trading",
    "illegal hawala transfer",
    "legitimate financial transaction",
    "normal daily conversation"
]

# High-risk categories that should trigger alerts
HIGH_RISK_CATEGORIES = [
    "mobile money fraud",
    "telebirr scam",
    "black market forex trading",
    "illegal hawala transfer"
]

# Model configuration
MODEL_NAME = "facebook/bart-large-mnli"
DEFAULT_CONFIDENCE_THRESHOLD = 70.0

# Application metadata
APP_TITLE = "FinGuard AI"
APP_ICON = "🛡️"
APP_VERSION = "1.0.0"