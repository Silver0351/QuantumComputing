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
                'revolutionary_cryptographic': False,
                'raptor_egg_amplifier': False
            }
        
        # Video click tracking
        if 'puzzle_videos_clicked' not in st.session_state:
            st.session_state.puzzle_videos_clicked = {
                'allspark_video': False,
                'development_insights_video': False,
                'cognitive_slavery_gridlock_video': False,
                'cymatic_visual_training_video': False,
                'raptor_pack_strategy_video': False  # In Revolutionary Cryptographic tab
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
        if tab_name in st.session_state.puzzle_tabs_visited and not st.session_state.puzzle_tabs_visited[tab_name]:
            st.session_state.puzzle_tabs_visited[tab_name] = True
            self.check_phase_one_completion()
    
    def mark_video_clicked(self, video_name):
        """Mark a specific video as clicked"""
        if video_name in st.session_state.puzzle_videos_clicked:
            st.session_state.puzzle_videos_clicked[video_name] = True
            self.check_phase_one_completion()
    
    def mark_cognitive_quantum_video_clicked(self):
        """Mark the Tesla Mind Simulation video as clicked"""
        st.session_state.cognitive_quantum_video_clicked = True
        self.check_phase_two_completion()
    
    def mark_cognitive_slavery_new_video_clicked(self):
        """Mark the new Cognitive Slavery Gridlock video as clicked"""
        st.session_state.cognitive_slavery_new_video_clicked = True
        self.check_phase_three_completion()
    
    def check_phase_one_completion(self):
        """Check if all riddle tabs and videos have been accessed"""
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
        return st.session_state.puzzle_unlocks['cognitive_quantum_simulator_red_x']
    
    def should_show_cognitive_slavery_new_video(self):
        """Check if new video should appear in Cognitive Slavery Gridlock tab"""
        return st.session_state.puzzle_unlocks['cognitive_slavery_new_video']
    
    def should_show_pixie_stick_red_x(self):
        """Check if red X should appear on Pixie Stick Analysis tab"""
        return st.session_state.puzzle_unlocks['pixie_stick_red_x']
    
    def should_show_final_video(self):
        """Check if final video should be accessible"""
        return st.session_state.puzzle_unlocks['final_video_unlocked']
    
    def get_progress_summary(self):
        """Get a summary of current puzzle progress for debugging"""
        return {
            'tabs_visited': st.session_state.puzzle_tabs_visited,
            'videos_clicked': st.session_state.puzzle_videos_clicked,
            'phase_1_complete': self.should_show_cognitive_quantum_red_x(),
            'phase_2_complete': self.should_show_cognitive_slavery_new_video(),
            'phase_3_complete': self.should_show_pixie_stick_red_x()
        }
    
    def create_video_click_tracker(self, video_name, video_url, display_text="🎬 Watch Video"):
        """Create a trackable video button that registers clicks and provides external link"""
        
        # Create a container for the video link
        video_container = st.container()
        
        with video_container:
            # Show tracking button first
            if st.button(f"▶️ Mark {display_text.replace('🎬 ', '')} as Watched", key=f"video_btn_{video_name}"):
                self.mark_video_clicked(video_name)
                st.success(f"✅ Video marked as watched! Progress updated.")
                st.rerun()
            
            # Always show the external link
            st.markdown(f"""
            <div style="background: linear-gradient(135deg, #1a1a2e, #16213e); padding: 12px; border-radius: 8px; 
                        border: 1px solid #4a90e2; margin: 8px 0;">
                <div style="text-align: center;">
                    <a href="{video_url}" target="_blank" style="text-decoration: none;">
                        <div style="background: linear-gradient(135deg, #ff6b6b, #ee5a24); padding: 10px 20px; 
                                    border-radius: 6px; color: white; font-weight: bold; display: inline-block;
                                    box-shadow: 0 4px 12px rgba(255, 107, 107, 0.3); transition: all 0.3s ease;">
                            🎬 {display_text.replace('🎬 ', '')}
                        </div>
                    </a>
                </div>
                <div style="text-align: center; margin-top: 8px; color: #a0a0a0; font-size: 12px;">
                    Click to open video in new tab
                </div>
            </div>
            """, unsafe_allow_html=True)

# Global puzzle box tracker instance
_global_tracker = None

def get_puzzle_tracker():
    """Get the global puzzle tracker instance"""
    global _global_tracker
    if _global_tracker is None:
        _global_tracker = PuzzleBoxTracker()
    return _global_tracker

# Create global instance for easy import
puzzle_tracker = None