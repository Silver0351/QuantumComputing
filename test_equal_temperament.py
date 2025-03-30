import traceback
import streamlit as st
import numpy as np
import plotly.graph_objects as go

def test_equal_temperament():
    try:
        # Create figure
        fig = go.Figure()
        
        # Reference frequency (A4 = 440 Hz)
        ref_freq = 440
        
        # Generate frequencies for one octave (12 semitones) in equal temperament
        semitones = list(range(-12, 13))
        print("Semitones:", semitones)
        
        frequencies = [ref_freq * (2 ** (st/12)) for st in semitones]
        print("Frequencies:", frequencies)
        
        # Generate note names
        note_names = []
        base_notes = ['A', 'A♯/B♭', 'B', 'C', 'C♯/D♭', 'D', 'D♯/E♭', 'E', 'F', 'F♯/G♭', 'G', 'G♯/A♭']
        
        for i in range(len(semitones)):
            octave = 4 + (semitones[i] + 9) // 12
            note_index = (semitones[i] + 9) % 12
            note_names.append(f"{base_notes[note_index]}{octave}")
        
        print("Note names:", note_names)
        
        # Create a successful test
        print("Test completed successfully!")
        return True
    except Exception as e:
        print("Error in equal temperament test:", type(e).__name__, str(e))
        print(traceback.format_exc())
        return False

if __name__ == "__main__":
    test_equal_temperament()