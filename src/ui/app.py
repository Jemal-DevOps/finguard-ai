"""
Main Streamlit application
"""
import streamlit as st
from src.ai.model import analyze_financial_threat
from src.ui.components import render_sidebar, render_header, render_analysis_report
from src.ui.styles import get_custom_css
from src.utils.helpers import validate_input_text
from src.utils.logger import setup_logger
from src.constants import APP_TITLE, APP_ICON

logger = setup_logger(__name__)

def main():
    """Main application entry point"""
    
    # Page configuration
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon=APP_ICON,
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    # Apply custom styles
    st.markdown(get_custom_css(), unsafe_allow_html=True)
    
    # Render UI components
    render_header()
    render_sidebar()
    
    # Main content area
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.subheader("📝 Analyze Communication")
        user_text = st.text_area(
            "Paste SMS, Telegram message, or social media post below:",
            height=200,
            placeholder="e.g., 'Dollar black market rate today is 120 birr. Call this number to exchange...'",
            help="The AI will analyze the semantic meaning to detect illicit financial activities."
        )
        
        analyze_btn = st.button(
            "🔍 Run Threat Analysis",
            type="primary",
            use_container_width=True
        )
    
    with col2:
        if analyze_btn:
            # Validate input
            is_valid, error_msg = validate_input_text(user_text)
            
            if not is_valid:
                st.error(error_msg)
            else:
                with st.spinner("🤖 AI is analyzing semantic patterns..."):
                    logger.info("Starting threat analysis")
                    label, score = analyze_financial_threat(user_text)
                    st.session_state['result'] = {'label': label, 'score': score}
                    logger.info(f"Analysis complete: {label} ({score}%)")
        
        # Display results
        if 'result' in st.session_state:
            render_analysis_report(st.session_state['result'])
        else:
            st.info("Awaiting input...")

if __name__ == "__main__":
    main()