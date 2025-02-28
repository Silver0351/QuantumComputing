"""
Rename dod_hacking_app.py to jail_break_app.py and update imports
"""
from components.dod_hacking_app import render_dod_hacking_app

def render_jail_break_app():
    """Wrapper function to maintain compatibility"""
    return render_dod_hacking_app()
