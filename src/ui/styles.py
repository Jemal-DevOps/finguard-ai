"""
UI styling and CSS
"""

CUSTOM_CSS = """
    <style>
    .main-header {
        font-size: 2.5rem;
        color: #003366;
        font-weight: bold;
        text-align: center;
        margin-bottom: 10px;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #555;
        text-align: center;
        margin-bottom: 30px;
    }
    .stButton>button {
        background-color: #003366;
        color: white;
        font-weight: bold;
        border: none;
        padding: 10px 24px;
        border-radius: 5px;
    }
    .stButton>button:hover {
        background-color: #004080;
    }
    </style>
"""

def get_custom_css() -> str:
    """Return custom CSS styles"""
    return CUSTOM_CSS
