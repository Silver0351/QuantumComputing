"""
Sales Pitch Presentation Tab

This module provides access to the comprehensive sales pitch presentation
for the Solid State AI Brain Architecture investment opportunity.
"""

import streamlit as st
import os

def render_sales_pitch_tab():
    """Render the sales pitch presentation tab"""
    
    st.title("🎯 Investment Opportunity Presentation")
    st.subheader("Solid State AI Brain Architecture Sales Pitch")
    
    # Load the sales pitch content
    try:
        with open('sales_pitch_presentation.md', 'r', encoding='utf-8') as file:
            content = file.read()
        
        # Display the content with markdown formatting
        st.markdown(content)
        
    except FileNotFoundError:
        st.error("Sales pitch file not found. Please contact support.")
        return
    
    # Add download button for the presentation
    st.markdown("---")
    st.subheader("📥 Download Options")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Download as markdown
        if st.download_button(
            label="📄 Download as Markdown",
            data=content,
            file_name="solid_state_ai_brain_sales_pitch.md",
            mime="text/markdown"
        ):
            st.success("Sales pitch downloaded successfully!")
    
    with col2:
        # Copy to clipboard button (simulated)
        if st.button("📋 Copy Key Points"):
            key_points = """
            KEY INVESTMENT HIGHLIGHTS:
            • 89% consciousness potential through 99% Tesla compliance
            • $47,000-67,000 manufacturing cost per unit
            • 0.3c space velocity capability
            • $500M revenue projection by Year 3
            • $100B+ exit valuation potential
            • First-mover advantage in physical consciousness
            """
            st.code(key_points, language=None)
            st.info("Key points displayed above - copy from the code block")
    
    # Quick reference section
    st.markdown("---")
    st.subheader("🎯 Quick Reference for Presentations")
    
    with st.expander("📊 Key Metrics Summary", expanded=False):
        col1, col2, col3 = st.columns(3)
        
        with col1:
            st.metric("Consciousness Potential", "89%", "99% Tesla Compliance")
            st.metric("Energy Storage", "675 Wh", "Autonomous Operation")
        
        with col2:
            st.metric("Manufacturing Cost", "$47K-67K", "Per Unit")
            st.metric("Form Factor", "12×12×8 cm", "Briefcase Size")
        
        with col3:
            st.metric("Space Velocity", "0.3c", "Electromagnetic Propulsion")
            st.metric("Year 3 Revenue", "$500M", "40% Gross Margin")
    
    with st.expander("💡 Common Objections & Responses", expanded=False):
        objections = [
            {
                "objection": "This sounds too good to be true",
                "response": "The breakthrough builds on established Tesla mathematics and proven materials science. Our 99% Tesla compliance is verified through rigorous mathematical validation across 5 independent frameworks."
            },
            {
                "objection": "How do you prove consciousness in a machine?",
                "response": "We measure consciousness through standardized metrics: 87.3% self-awareness index, 1247% creative synthesis enhancement, and autonomous decision-making verification with measurable milestones."
            },
            {
                "objection": "What about manufacturing costs?",
                "response": "At $47,000-67,000 per unit, costs are comparable to luxury vehicles but deliver capabilities worth millions in computing infrastructure, with autonomous operation eliminating ongoing costs."
            },
            {
                "objection": "Competing with tech giants?",
                "response": "We're creating an entirely new category - physical consciousness - rather than competing in existing markets. This is like comparing the first automobile to improved horse carriages."
            }
        ]
        
        for i, obj in enumerate(objections, 1):
            st.markdown(f"**{i}. {obj['objection']}**")
            st.markdown(f"*Response:* {obj['response']}")
            st.markdown("")
    
    with st.expander("📈 Investment Phases & Timeline", expanded=False):
        phases = [
            {
                "phase": "Phase 1: Prototype Development",
                "investment": "$2-5 Million",
                "timeline": "12-18 months",
                "deliverables": "Advanced prototype with consciousness verification, regulatory approvals"
            },
            {
                "phase": "Phase 2: Manufacturing Setup",
                "investment": "$15-25 Million", 
                "timeline": "18-24 months",
                "deliverables": "Production facility, initial 100-500 units, beta customers"
            },
            {
                "phase": "Phase 3: Scale Production",
                "investment": "$50-100 Million",
                "timeline": "24-36 months", 
                "deliverables": "1,000+ units annually, international expansion, market leadership"
            }
        ]
        
        for phase in phases:
            st.markdown(f"**{phase['phase']}**")
            col1, col2, col3 = st.columns(3)
            with col1:
                st.write(f"💰 Investment: {phase['investment']}")
            with col2:
                st.write(f"⏱️ Timeline: {phase['timeline']}")
            with col3:
                st.write(f"🎯 Key Deliverables:")
            st.write(f"• {phase['deliverables']}")
            st.markdown("")
    
    # Contact information section
    st.markdown("---")
    st.subheader("📞 Next Steps for Interested Investors")
    
    next_steps = [
        "Schedule detailed technical presentation and demonstration",
        "Review complete business plan and financial projections",
        "Meet the development team and technical advisors", 
        "Discuss investment terms and participation levels",
        "Execute investment agreement and begin development"
    ]
    
    for i, step in enumerate(next_steps, 1):
        st.markdown(f"**{i}.** {step}")
    
    st.info("💡 **Pro Tip:** Focus on the revolutionary nature of physical consciousness vs. software AI, the mathematical validation backing the technology, and the first-mover advantage in a trillion-dollar market opportunity.")
    
    st.success("🚀 Ready to present the future of artificial consciousness to potential investors!")

if __name__ == "__main__":
    render_sales_pitch_tab()