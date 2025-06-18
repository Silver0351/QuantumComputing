"""
Rebuilt Puzzle Box Tracker System - Simplified and Bulletproof
Eliminates double counting and duplicate button issues
"""

import streamlit as st

class SimplePuzzleTracker:
    """Simplified puzzle tracker with bulletproof counting"""
    
    def __init__(self):
        self.init_state()
    
    def init_state(self):
        """Initialize session state variables"""
        if 'simple_tabs_visited' not in st.session_state:
            st.session_state.simple_tabs_visited = set()
        
        if 'simple_videos_clicked' not in st.session_state:
            st.session_state.simple_videos_clicked = set()
        
        if 'simple_unlocks' not in st.session_state:
            st.session_state.simple_unlocks = set()
    
    def visit_tab(self, tab_name):
        """Mark tab as visited (only once)"""
        if tab_name not in st.session_state.simple_tabs_visited:
            st.session_state.simple_tabs_visited.add(tab_name)
            return True  # First visit
        return False  # Already visited
    
    def click_video(self, video_name):
        """Mark video as clicked (only once)"""
        if video_name not in st.session_state.simple_videos_clicked:
            st.session_state.simple_videos_clicked.add(video_name)
            return True  # First click
        return False  # Already clicked
    
    def get_tab_count(self):
        """Get number of unique tabs visited"""
        return len(st.session_state.simple_tabs_visited)
    
    def get_video_count(self):
        """Get number of unique videos clicked"""
        return len(st.session_state.simple_videos_clicked)
    
    def display_progress(self):
        """Display current progress"""
        st.markdown("### 🧩 Puzzle Box Tracker")
        
        if st.button("🔄 Refresh Progress"):
            st.rerun()
        
        # Progress bars
        tab_progress = self.get_tab_count() / 7
        video_progress = self.get_video_count() / 5
        
        st.write(f"Riddle Tabs: {self.get_tab_count()}/7")
        st.progress(tab_progress)
        
        st.write(f"Videos: {self.get_video_count()}/5")
        st.progress(video_progress)
        
        st.write("Unlock Phases:")
        if self.get_tab_count() >= 4 and self.get_video_count() >= 2:
            st.write("🏆 Phase I ⭐ Phase II ⭐ Phase III")
        elif self.get_tab_count() >= 2:
            st.write("🏆 Phase I ⭐ Phase II")
        else:
            st.write("🏆 Phase I")
        
        st.write("🔍 *Explore riddle tabs to progress...*")

def get_simple_tracker():
    """Get singleton tracker instance"""
    if 'simple_tracker' not in st.session_state:
        st.session_state.simple_tracker = SimplePuzzleTracker()
    return st.session_state.simple_tracker

def create_simple_video_button(video_name, video_url, button_text):
    """Create a simple video button that tracks and opens link"""
    tracker = get_simple_tracker()
    
    # Single button that handles everything
    if st.button(f"🎬 {button_text}", key=f"simple_{video_name}", type="primary"):
        # Track the click
        is_new_click = tracker.click_video(video_name)
        
        if is_new_click:
            st.success(f"✅ {button_text} marked as watched! Progress updated.")
        
        # Open video in new tab using JavaScript
        st.markdown(f"""
        <script>
        setTimeout(function() {{
            window.open('{video_url}', '_blank');
        }}, 500);
        </script>
        """, unsafe_allow_html=True)
        
        st.rerun()
    
    # Backup link
    st.markdown(f"""
    <div style="text-align: center; margin: 5px 0;">
        <a href="{video_url}" target="_blank" style="color: #888; font-size: 12px;">
            Direct link (if button doesn't work)
        </a>
    </div>
    """, unsafe_allow_html=True)