"""
Reusable UI components
"""
import streamlit as st
from typing import Dict
from src.utils.helpers import format_confidence_score, is_high_risk
from src.constants import HIGH_RISK_CATEGORIES

def render_sidebar():
    """Render the sidebar with app information"""
    with st.sidebar:
        st.header("ℹ️ About FinGuard")
        st.write("""
        FinGuard AI uses advanced Natural Language Processing 
        (Zero-Shot Classification) to monitor digital communications.
        
        **Core Capabilities:**
        - 🔍 Detect Mobile Money Fraud
        - 🚨 Flag Black Market Forex Solicitations
        - 🇪🇹 Bilingual Support (English/Amharic)
        """)
        st.divider()
        st.caption("Built for INSA Summer Camp 2026")

def render_header():
    """Render the main header"""
    st.markdown('<p class="main-header">🛡️ FinGuard AI</p>', unsafe_allow_html=True)
    st.markdown(
        '<p class="sub-header">Protecting Ethiopia\'s Digital Financial Infrastructure</p>',
        unsafe_allow_html=True
    )

def render_analysis_report(result: Dict[str, any]):
    """
    Render the analysis report.
    
    Args:
        result: Dictionary with 'label' and 'score'
    """
    st.subheader("📊 Analysis Report")
    
    label = result['label']
    score = result['score']
    
    if is_high_risk(label, HIGH_RISK_CATEGORIES):
        st.error(f"**🚨 THREAT DETECTED**")
        st.metric(
            label="Category",
            value=label.upper(),
            delta=f"{format_confidence_score(score)} Confidence"
        )
        st.markdown("**Recommended Action:** Flag for review by financial authorities.")
    else:
        st.success(f"**✅ LOW RISK**")
        st.metric(
            label="Category",
            value=label.capitalize(),
            delta=f"{format_confidence_score(score)} Confidence"
        )
        st.markdown("**Recommended Action:** No action required.")