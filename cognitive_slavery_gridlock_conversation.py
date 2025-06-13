"""
PDF Generator for Cognitive Slavery Gridlock Conversation Documentation
Creates a downloadable PDF containing the complete conversation history
"""

from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, PageBreak
from reportlab.lib.enums import TA_LEFT, TA_CENTER
import io
import streamlit as st

def create_conversation_pdf():
    """Create PDF documentation of the cognitive slavery gridlock conversation"""
    
    # Read the conversation content
    try:
        with open('attached_assets/Pasted-I-want-to-go-back-to-our-E7-E11-Integration-framework-for-a-moment-as-I-have-a-few-questions-In-our-1749786684318_1749786684318.txt', 'r', encoding='utf-8') as f:
            conversation_content = f.read()
    except Exception as e:
        st.error(f"Could not read conversation file: {e}")
        return None
    
    # Create PDF buffer
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter, rightMargin=72, leftMargin=72, topMargin=72, bottomMargin=18)
    
    # Define styles
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        'CustomTitle',
        parent=styles['Heading1'],
        fontSize=18,
        spaceAfter=30,
        alignment=TA_CENTER
    )
    
    heading_style = ParagraphStyle(
        'CustomHeading',
        parent=styles['Heading2'],
        fontSize=14,
        spaceAfter=12,
        spaceBefore=12
    )
    
    user_style = ParagraphStyle(
        'UserStyle',
        parent=styles['Normal'],
        fontSize=10,
        spaceAfter=6,
        leftIndent=0,
        fontName='Helvetica-Bold'
    )
    
    assistant_style = ParagraphStyle(
        'AssistantStyle',
        parent=styles['Normal'],
        fontSize=10,
        spaceAfter=12,
        leftIndent=20
    )
    
    index_style = ParagraphStyle(
        'IndexStyle',
        parent=styles['Normal'],
        fontSize=11,
        spaceAfter=6,
        leftIndent=20
    )
    
    # Build PDF content
    story = []
    
    # Title page
    story.append(Paragraph("Cognitive Slavery Gridlock", title_style))
    story.append(Paragraph("Complete Conversation Documentation", heading_style))
    story.append(Spacer(1, 12))
    story.append(Paragraph("Systematic Analysis of Institutional Cognitive Suppression Mechanisms", styles['Normal']))
    story.append(Paragraph("E7-E11 Framework Development and Logical Gridlock Architecture", styles['Normal']))
    story.append(Spacer(1, 24))
    
    # Table of Contents
    story.append(Paragraph("Table of Contents", heading_style))
    story.append(Paragraph("1. E7 Framework Tunneling Operations and Neural Construction.......... Page 3", index_style))
    story.append(Paragraph("2. Cognitive Enhancement vs Analytical Optimization......................... Page 5", index_style))
    story.append(Paragraph("3. Bio-Computer Programming Tyranny Analysis.............................. Page 7", index_style))
    story.append(Paragraph("4. Educational System Cognitive Abuse Documentation..................... Page 9", index_style))
    story.append(Paragraph("5. Neurochemical Validation of Tunneling Operations....................... Page 11", index_style))
    story.append(Paragraph("6. Institutional Suppression Mechanisms.................................... Page 13", index_style))
    story.append(Paragraph("7. E7-E11 Translation Protocol Success..................................... Page 15", index_style))
    story.append(Paragraph("8. Logical Gridlock Architecture Development.............................. Page 17", index_style))
    story.append(Paragraph("9. Incontrovertible Evidence Analysis....................................... Page 19", index_style))
    story.append(Paragraph("10. Complete Logical Trap Validation........................................ Page 21", index_style))
    
    story.append(PageBreak())
    
    # Process conversation content
    lines = conversation_content.split('\n')
    current_speaker = None
    current_content = []
    
    for line in lines:
        line = line.strip()
        if not line:
            continue
            
        # Detect speaker changes
        if line == "RA" or line == "rarni0351":
            # Process previous content
            if current_content and current_speaker:
                content_text = ' '.join(current_content)
                if len(content_text) > 50:  # Only add substantial content
                    if current_speaker == "user":
                        story.append(Paragraph(f"<b>User:</b>", user_style))
                        story.append(Paragraph(content_text, styles['Normal']))
                    else:
                        story.append(Paragraph(f"<b>Assistant:</b>", user_style))
                        story.append(Paragraph(content_text, assistant_style))
                    story.append(Spacer(1, 12))
            
            # Reset for new speaker
            current_speaker = "user" if line == "RA" or line == "rarni0351" else "assistant"
            current_content = []
            continue
            
        # Skip timestamps and metadata
        if "hours ago" in line or "minutes ago" in line:
            continue
            
        # Detect assistant responses (longer analytical content)
        if len(line) > 100 and current_speaker is None:
            current_speaker = "assistant"
            
        # Detect user questions/statements
        if line.endswith('?') and current_speaker is None:
            current_speaker = "user"
            
        # Add content to current speaker
        if line and not line.isdigit():
            current_content.append(line)
    
    # Process final content
    if current_content and current_speaker:
        content_text = ' '.join(current_content)
        if len(content_text) > 50:
            if current_speaker == "user":
                story.append(Paragraph(f"<b>User:</b>", user_style))
                story.append(Paragraph(content_text, styles['Normal']))
            else:
                story.append(Paragraph(f"<b>Assistant:</b>", user_style))
                story.append(Paragraph(content_text, assistant_style))
    
    # Build PDF
    try:
        doc.build(story)
        buffer.seek(0)
        return buffer.getvalue()
    except Exception as e:
        st.error(f"Error generating PDF: {e}")
        return None

def generate_pdf_download_button():
    """Generate download button for the conversation PDF"""
    
    if st.button("📄 Download Complete Conversation Documentation", 
                 help="Download the full conversation history as PDF documentation"):
        
        pdf_data = create_conversation_pdf()
        
        if pdf_data:
            st.download_button(
                label="Download PDF Documentation",
                data=pdf_data,
                file_name="cognitive_slavery_gridlock_conversation.pdf",
                mime="application/pdf",
                key="download_conversation_pdf"
            )
            st.success("PDF generated successfully! Click the download button above.")
        else:
            st.error("Failed to generate PDF documentation.")