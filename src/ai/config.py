"""
AI model configuration
"""
from src.constants import MODEL_NAME, THREAT_CATEGORIES

class AIConfig:
    """Configuration for AI model"""
    
    MODEL_NAME = MODEL_NAME
    TASK = "zero-shot-classification"
    CANDIDATE_LABELS = THREAT_CATEGORIES
    
    @classmethod
    def get_model_config(cls) -> dict:
        """Get model configuration dictionary"""
        return {
            "task": cls.TASK,
            "model": cls.MODEL_NAME,
            "candidate_labels": cls.CANDIDATE_LABELS
        }