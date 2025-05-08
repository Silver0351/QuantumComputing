"""
Script to update the AI Training tab file with handlers for the new training modules.

This script will add the new tab category handlers for Temporal Energy Circuits and
Conjugate Circuits in the components/ai_training_tab.py file.
"""

import os
import re

def add_new_tab_handlers():
    """Add handlers for Temporal Energy Circuits and Conjugate Circuits tabs."""
    file_path = "components/ai_training_tab.py"
    
    with open(file_path, "r") as f:
        content = f.read()
    
    # Define the tab category handler for Plasma Light Sound Circuit
    plasma_pattern = r'elif tab_category == "Plasma Light Sound Circuit":\s+train_tab1 = None\s+train_tab2 = None\s+train_tab3 = None\s+train_tab4 = None\s+train_tab5 = None\s+train_tab6 = None\s+train_tab7 = None\s+train_tab8 = None\s+train_tab9 = None\s+train_tab10 = None\s+train_tab11 = None\s+train_tab12 = None\s+train_tab13 = None'
    
    # Define the new tab category handlers to add
    new_tab_handlers = '''

        elif tab_category == "Temporal Energy Circuits":
            train_tab1 = None
            train_tab2 = None
            train_tab3 = None
            train_tab4 = None
            train_tab5 = None
            train_tab6 = None
            train_tab7 = None
            train_tab8 = None
            train_tab9 = None
            train_tab10 = None
            train_tab11 = None
            train_tab12 = None
            train_tab13 = None
            
            # Import and use the Temporal Energy Circuits tab renderer
            try:
                from components.temporal_energy_tab import render_temporal_energy_tabs
                render_temporal_energy_tabs()
            except Exception as e:
                st.error(f"Error loading Temporal Energy Circuits training module: {str(e)}")
                
        elif tab_category == "Conjugate Circuits":
            train_tab1 = None
            train_tab2 = None
            train_tab3 = None
            train_tab4 = None
            train_tab5 = None
            train_tab6 = None
            train_tab7 = None
            train_tab8 = None
            train_tab9 = None
            train_tab10 = None
            train_tab11 = None
            train_tab12 = None
            train_tab13 = None
            
            # Import and use the Conjugate Circuits tab renderer
            try:
                from components.conjugate_circuits_training_tab import render_conjugate_circuits_tabs
                render_conjugate_circuits_tabs()
            except Exception as e:
                st.error(f"Error loading Conjugate Circuits training module: {str(e)}")'''
    
    # Find where to insert the new tab handlers
    mathematical_proofs_pattern = r'elif tab_category == "Mathematical Proofs":'
    if re.search(mathematical_proofs_pattern, content):
        # If Mathematical Proofs section exists, insert before it
        updated_content = content.replace(
            'elif tab_category == "Mathematical Proofs":', 
            new_tab_handlers + '\n        \n        elif tab_category == "Mathematical Proofs":'
        )
    else:
        # If it doesn't exist, insert after Plasma Light Sound Circuit
        if re.search(plasma_pattern, content):
            updated_content = re.sub(
                plasma_pattern,
                plasma_pattern + new_tab_handlers,
                content
            )
        else:
            print("Error: Could not find a suitable location to insert the new tab handlers")
            return False
    
    # Save the updated file
    with open(file_path, "w") as f:
        f.write(updated_content)
    
    print(f"Successfully updated {file_path} with handlers for Temporal Energy Circuits and Conjugate Circuits tabs")
    return True

if __name__ == "__main__":
    add_new_tab_handlers()