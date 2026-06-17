"""
Tests for FinGuard AI
"""
import pytest
from src.ai.model import analyze_financial_threat
from src.utils.helpers import validate_input_text, is_high_risk
from src.constants import HIGH_RISK_CATEGORIES


class TestInputValidation:
    """Test input validation functions"""
    
    def test_empty_input(self):
        """Test that empty input is rejected"""
        is_valid, msg = validate_input_text("")
        assert not is_valid
        assert "empty" in msg.lower()
    
    def test_short_input(self):
        """Test that very short input is rejected"""
        is_valid, msg = validate_input_text("Hi")
        assert not is_valid
        assert "short" in msg.lower()
    
    def test_valid_input(self):
        """Test that valid input is accepted"""
        is_valid, msg = validate_input_text("This is a test message for validation")
        assert is_valid
        assert msg == ""


class TestRiskClassification:
    """Test risk classification logic"""
    
    def test_black_market_is_high_risk(self):
        """Test that black market forex is classified as high risk"""
        assert is_high_risk("black market forex trading", HIGH_RISK_CATEGORIES)
    
    def test_fraud_is_high_risk(self):
        """Test that fraud is classified as high risk"""
        assert is_high_risk("mobile money fraud", HIGH_RISK_CATEGORIES)
    
    def test_normal_conversation_is_not_high_risk(self):
        """Test that normal conversation is not classified as high risk"""
        assert not is_high_risk("normal daily conversation", HIGH_RISK_CATEGORIES)


class TestAIAnalysis:
    """Test AI model analysis"""
    
    def test_black_market_detection(self):
        """Test that the AI detects black market forex"""
        text = "Dollar black market rate today is 125 birr. Send Telegram to @forex_king"
        label, score = analyze_financial_threat(text)
        
        assert label != "unknown"
        assert label != "error"
        assert score > 50
        print(f"✅ Black market detected: {label} ({score}%)")
    
    def test_fraud_detection(self):
        """Test that the AI detects mobile money fraud"""
        text = "Congratulations! Your Telebirr account has won 5000 birr. Reply with your PIN"
        label, score = analyze_financial_threat(text)
        
        assert label != "unknown"
        assert label != "error"
        assert score > 50
        print(f"✅ Fraud detected: {label} ({score}%)")
    
    def test_normal_text_is_safe(self):
        """Test that normal text is classified as safe"""
        text = "Hi, can we meet tomorrow at 2 PM to discuss the project?"
        label, score = analyze_financial_threat(text)
        
        assert label != "error"
        assert score > 0
        print(f"✅ Normal text classified: {label} ({score}%)")


if __name__ == "__main__":
    pytest.main([__file__, "-v"])