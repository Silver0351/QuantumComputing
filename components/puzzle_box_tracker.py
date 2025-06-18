"""
Puzzle Box Tracker System
Manages the sophisticated trigger system for unlocking hidden content
based on user exploration behavior across riddle tabs and video interactions
"""

import streamlit as st

class PuzzleBoxTracker:
    """Tracks user progress through the riddle system and unlocks content progressively"""
    
    def __init__(self):
        """Initialize puzzle box tracking system"""
        self.initialize_session_state()
    
    def initialize_session_state(self):
        """Initialize all tracking variables in session state"""
        
        # Tab visit tracking
        if 'puzzle_tabs_visited' not in st.session_state:
            st.session_state.puzzle_tabs_visited = {
                'allspark': False,
                'development_insights': False,
                'butterfly_effect': False,
                'cognitive_slavery_gridlock': False,
                'cymatic_visual_training': False,
                'revolutionary_cryptographic_framework': False,
                'raptor_egg_amplifier': False
            }
        
        # Video click tracking
        if 'puzzle_videos_clicked' not in st.session_state:
            st.session_state.puzzle_videos_clicked = {
                'transformers_dam_scene': False,
                'fringe_genius_killer': False,
                'hackerman_hack_time': False,
                'clever_girl_club': False,
                'tesla_mind_simulation': False
            }
        
        # Unlock status tracking
        if 'puzzle_unlocks' not in st.session_state:
            st.session_state.puzzle_unlocks = {
                'cognitive_quantum_simulator_red_x': False,
                'cognitive_slavery_new_video': False,
                'pixie_stick_red_x': False,
                'final_video_unlocked': False
            }
        
        # Meta tracking
        if 'cognitive_quantum_video_clicked' not in st.session_state:
            st.session_state.cognitive_quantum_video_clicked = False
        
        if 'cognitive_slavery_new_video_clicked' not in st.session_state:
            st.session_state.cognitive_slavery_new_video_clicked = False
    
    def mark_tab_visited(self, tab_name):
        """Mark a specific riddle tab as visited"""
        self.initialize_session_state()
        if tab_name in st.session_state.puzzle_tabs_visited:
            st.session_state.puzzle_tabs_visited[tab_name] = True
            self.check_phase_one_completion()
    
    def mark_video_clicked(self, video_name):
        """Mark a specific video as clicked"""
        self.initialize_session_state()
        if video_name in st.session_state.puzzle_videos_clicked:
            st.session_state.puzzle_videos_clicked[video_name] = True
            self.check_phase_one_completion()
    
    def mark_cognitive_quantum_video_clicked(self):
        """Mark the Tesla Mind Simulation video as clicked"""
        self.initialize_session_state()
        st.session_state.cognitive_quantum_video_clicked = True
        self.check_phase_two_completion()
    
    def mark_cognitive_slavery_new_video_clicked(self):
        """Mark the new Cognitive Slavery Gridlock video as clicked"""
        self.initialize_session_state()
        st.session_state.cognitive_slavery_new_video_clicked = True
        self.check_phase_three_completion()
    
    def check_phase_one_completion(self):
        """Check if all riddle tabs and videos have been accessed"""
        self.initialize_session_state()
        all_tabs_visited = all(st.session_state.puzzle_tabs_visited.values())
        all_videos_clicked = all(st.session_state.puzzle_videos_clicked.values())
        
        if all_tabs_visited and all_videos_clicked:
            st.session_state.puzzle_unlocks['cognitive_quantum_simulator_red_x'] = True
    
    def check_phase_two_completion(self):
        """Check if Cognitive Quantum Simulator video has been clicked"""
        if (st.session_state.cognitive_quantum_video_clicked and 
            st.session_state.puzzle_unlocks['cognitive_quantum_simulator_red_x']):
            st.session_state.puzzle_unlocks['cognitive_slavery_new_video'] = True
    
    def check_phase_three_completion(self):
        """Check if new Cognitive Slavery video has been clicked"""
        if (st.session_state.cognitive_slavery_new_video_clicked and 
            st.session_state.puzzle_unlocks['cognitive_slavery_new_video']):
            st.session_state.puzzle_unlocks['pixie_stick_red_x'] = True
            st.session_state.puzzle_unlocks['final_video_unlocked'] = True
    
    def should_show_cognitive_quantum_red_x(self):
        """Check if red X should appear on Cognitive Quantum Simulator tab"""
        self.initialize_session_state()  # Ensure session state is initialized
        return st.session_state.puzzle_unlocks['cognitive_quantum_simulator_red_x']
    
    def should_show_cognitive_slavery_new_video(self):
        """Check if new video should appear in Cognitive Slavery Gridlock tab"""
        self.initialize_session_state()
        return st.session_state.puzzle_unlocks['cognitive_slavery_new_video']
    
    def should_show_pixie_stick_red_x(self):
        """Check if red X should appear on Pixie Stick Analysis tab"""
        self.initialize_session_state()
        return st.session_state.puzzle_unlocks['pixie_stick_red_x']
    
    def should_show_final_video(self):
        """Check if final video should be accessible"""
        return st.session_state.puzzle_unlocks['final_video_unlocked']
    
    def get_progress_summary(self):
        """Get a summary of current puzzle progress for debugging"""
        tabs_completed = sum(st.session_state.puzzle_tabs_visited.values())
        videos_completed = sum(st.session_state.puzzle_videos_clicked.values())
        
        return {
            'tabs_visited': f"{tabs_completed}/7",
            'videos_clicked': f"{videos_completed}/5",
            'phase_1_complete': self.should_show_cognitive_quantum_red_x(),
            'phase_2_complete': self.should_show_cognitive_slavery_new_video(),
            'phase_3_complete': self.should_show_pixie_stick_red_x()
        }
    
    def create_video_click_tracker(self, video_name, video_url, display_text="🎬 Watch Video"):
        """Create a trackable video link that registers clicks"""
        
        # Create the link with JavaScript to track clicks
        video_html = f"""
        <div style="margin: 10px 0;">
            <a href="{video_url}" target="_blank" 
               onclick="window.parent.postMessage({{type: 'video_click', video: '{video_name}'}}, '*')"
               style="color: #4fc3f7; text-decoration: none; font-weight: bold;">
               {display_text}
            </a>
        </div>
        """
        
        st.markdown(video_html, unsafe_allow_html=True)
        
        # Also provide a button alternative for better tracking
        if st.button(f"▶️ {display_text.replace('🎬 ', '')}", key=f"video_btn_{video_name}"):
            self.mark_video_clicked(video_name)
            st.markdown(f"**Opening video...** [Click here if video doesn't open automatically]({video_url})")
            # Force page refresh to update state
            pass
    
    def display_video_link(self, video_name, video_url, display_text, description):
        """
        Display a video link with tracking capabilities
        
        Args:
            video_name: Unique identifier for the video
            video_url: URL of the video
            display_text: Text to display for the video link
            description: Description text for the video
        """
        # Extract video ID from YouTube URL
        video_id = video_url.split('/')[-1].split('?')[0]
        if 'v=' in video_url:
            video_id = video_url.split('v=')[1].split('&')[0]
        
        # Create HTML for video display with tracking
        video_html = f"""
        <div style="text-align: center; margin-bottom: 20px; padding: 15px; background: linear-gradient(135deg, #1a1a1a, #2c3e50); border-radius: 10px; border: 1px solid #444;">
            <a href="{video_url}" target="_blank" style="text-decoration: none;" onclick="trackVideoClick('{video_name}')">
                <img src="https://i.ytimg.com/vi/{video_id}/maxresdefault.jpg" alt="{display_text}" style="width: 100%; max-width: 600px; border-radius: 8px; box-shadow: 0 4px 12px rgba(0,0,0,0.4);">
                <div style="margin-top: 12px;">
                    <h3 style="color: #3498db; margin: 8px 0; font-size: 18px; text-shadow: 0 2px 4px rgba(0,0,0,0.5);">
                        {display_text}
                    </h3>
                    <p style="color: #e74c3c; font-size: 13px; margin-top: 10px; font-weight: bold;">
                        🔥 {description}
                    </p>
                </div>
            </a>
        </div>
        
        <script>
        function trackVideoClick(videoName) {{
            // Mark video as clicked in session state
            window.parent.postMessage({{type: 'video_clicked', video: videoName}}, '*');
        }}
        </script>
        """
        
        st.markdown(video_html, unsafe_allow_html=True)
        
        # Track the click when the link is accessed
        self.mark_video_clicked(video_name)
        
        # Also provide a button alternative for better tracking
        if st.button(f"▶️ {display_text.replace('🎬 ', '')}", key=f"video_btn_{video_name}"):
            self.mark_video_clicked(video_name)
            st.markdown(f"**Opening video...** [Click here if video doesn't open automatically]({video_url})")
            # Force page refresh to update state
            pass

# Global puzzle box tracker instance
puzzle_tracker = PuzzleBoxTracker()