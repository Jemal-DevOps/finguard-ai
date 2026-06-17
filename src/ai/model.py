"""
AI model loading and inference
"""
import streamlit as st
from transformers import pipeline
from typing import Tuple, Optional
from src.utils.logger import setup_logger
from src.ai.config import AIConfig
from src.constants import THREAT_CATEGORIES

logger = setup_logger(__name__)

@st.cache_resource
def load_model() -> pipeline:
    """
    Load and cache the AI model.
    
    Returns:
        Loaded pipeline instance
    """
    logger.info(f"Loading AI model: {AIConfig.MODEL_NAME}")
    try:
        model = pipeline(
            AIConfig.TASK,
            model=AIConfig.MODEL_NAME
        )
        logger.info("Model loaded successfully")
        return model
    except Exception as e:
        logger.error(f"Failed to load model: {str(e)}")
        raise

def analyze_financial_threat(text: str) -> Tuple[str, float]:
    """
    Analyze text for financial threats.
    
    Args:
        text: Input text to analyze
        
    Returns:
        Tuple of (predicted_category, confidence_score)
    """
    if not text or not text.strip():
        logger.warning("Empty text provided for analysis")
        return "unknown", 0.0
    
    logger.info(f"Analyzing text of length: {len(text)}")
    
    try:
        classifier = load_model()
        result = classifier(text, THREAT_CATEGORIES)
        
        top_label = result['labels'][0]
        top_score = round(result['scores'][0] * 100, 2)
        
        logger.info(f"Analysis complete: {top_label} ({top_score}%)")
        return top_label, top_score
        
    except Exception as e:
        logger.error(f"Analysis failed: {str(e)}")
        return "error", 0.0