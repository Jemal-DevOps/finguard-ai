"""
Helper functions for FinGuard AI
"""
from typing import Tuple

def format_confidence_score(score: float) -> str:
    """
    Format confidence score for display.
    
    Args:
        score: Confidence score (0-100)
        
    Returns:
        Formatted string with percentage
    """
    return f"{score:.2f}%"

def is_high_risk(category: str, high_risk_categories: list) -> bool:
    """
    Check if a category is high risk.
    
    Args:
        category: Predicted category
        high_risk_categories: List of high-risk categories
        
    Returns:
        True if category is high risk, False otherwise
    """
    return category.lower() in [c.lower() for c in high_risk_categories]

def validate_input_text(text: str) -> Tuple[bool, str]:
    """
    Validate input text.
    
    Args:
        text: Input text to validate
        
    Returns:
        Tuple of (is_valid, error_message)
    """
    if not text or not text.strip():
        return False, "Input text cannot be empty"
    
    if len(text.strip()) < 10:
        return False, "Input text is too short (minimum 10 characters)"
    
    if len(text.strip()) > 5000:
        return False, "Input text is too long (maximum 5000 characters)"
    
    return True, ""