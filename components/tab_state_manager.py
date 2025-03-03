"""Manages tab states using Bloch sphere representation and audio encoding"""
import numpy as np
import psycopg2
import json
import os
import hashlib
from typing import Dict, Optional, Tuple, List
import logging

logger = logging.getLogger(__name__)

class TabStateManager:
    def __init__(self):
        """Initialize database connection and state management"""
        self.db_url = os.environ.get('DATABASE_URL')
        self._init_db_connection()

    def _init_db_connection(self):
        """Initialize database connection with error handling"""
        try:
            self.conn = psycopg2.connect(self.db_url)
            self.cursor = self.conn.cursor()
            logger.info("Database connection established")
        except Exception as e:
            logger.error(f"Database connection failed: {str(e)}")
            raise

    def get_tab_state(self, tab_name: str) -> Optional[Dict]:
        """Get quantum state representation of a tab"""
        try:
            self.cursor.execute("""
                SELECT theta, phi, amplitude, phase, audio_frequency, content_hash
                FROM tab_quantum_states 
                WHERE tab_name = %s
            """, (tab_name,))
            result = self.cursor.fetchone()

            if result:
                state_vector = self._calculate_state_vector(result[0], result[1])
                return {
                    'theta': result[0],
                    'phi': result[1],
                    'amplitude': result[2],
                    'phase': result[3],
                    'audio_frequency': result[4],
                    'content_hash': result[5],
                    'state_vector': state_vector,
                    'bloch_coordinates': self._calculate_bloch_coordinates(state_vector)
                }
            return None
        except Exception as e:
            logger.error(f"Error getting tab state: {str(e)}")
            return None

    def create_checkpoint(self, tab_name: str) -> bool:
        """Create a checkpoint for tab state with serial syntax linking"""
        try:
            state = self.get_tab_state(tab_name)
            if not state:
                return False

            # Generate checkpoint hash
            checkpoint_hash = self._generate_checkpoint_hash(state)

            # Check for existing checkpoint
            self.cursor.execute("""
                SELECT id FROM tab_checkpoints
                WHERE checkpoint_hash = %s AND tab_name = %s
            """, (checkpoint_hash, tab_name))

            if not self.cursor.fetchone():
                # Create new checkpoint
                self.cursor.execute("""
                    INSERT INTO tab_checkpoints (
                        tab_name,
                        state_vector,
                        static_component,
                        dynamic_component,
                        checkpoint_hash,
                        created_at
                    )
                    VALUES (%s, %s, %s, %s, %s, CURRENT_TIMESTAMP)
                """, (
                    tab_name,
                    json.dumps([complex(x) for x in state['state_vector']]),
                    json.dumps({'theta': state['theta'], 'phi': state['phi']}),
                    json.dumps({
                        'amplitude': state['amplitude'],
                        'phase': state['phase'],
                        'audio_frequency': state['audio_frequency']
                    }),
                    checkpoint_hash
                ))
                self.conn.commit()
            return True
        except Exception as e:
            logger.error(f"Error creating checkpoint: {str(e)}")
            self.conn.rollback()
            return False

    def _generate_checkpoint_hash(self, state: Dict) -> str:
        """Generate unique hash for checkpoint state"""
        state_str = (
            f"{state['theta']}{state['phi']}"
            f"{state['amplitude']}{state['phase']}"
            f"{state['audio_frequency']}"
        )
        return hashlib.sha256(state_str.encode()).hexdigest()

    def get_tab_navigation(self, tab_name: str) -> List[Dict]:
        """Get navigation links for a tab"""
        try:
            self.cursor.execute("""
                SELECT target_tab, button_label, theta_transition, phi_transition 
                FROM tab_navigation
                WHERE source_tab = %s
            """, (tab_name,))
            results = self.cursor.fetchall()

            return [{
                'target_tab': row[0],
                'button_label': row[1],
                'transition_coords': {
                    'theta': row[2],
                    'phi': row[3]
                }
            } for row in results]
        except Exception as e:
            logger.error(f"Error getting tab navigation: {str(e)}")
            return []

    def get_all_tab_states(self) -> List[Dict]:
        """Get all tab states for navigation structure"""
        try:
            self.cursor.execute("""
                SELECT 
                    ts.tab_name,
                    ts.theta,
                    ts.phi,
                    ts.amplitude,
                    ts.phase,
                    ts.audio_frequency,
                    ts.content_hash,
                    COUNT(tc.id) as checkpoint_count
                FROM tab_quantum_states ts
                LEFT JOIN tab_checkpoints tc ON ts.tab_name = tc.tab_name
                GROUP BY ts.tab_name, ts.theta, ts.phi, ts.amplitude, ts.phase, 
                         ts.audio_frequency, ts.content_hash
                ORDER BY ts.tab_name
            """)
            results = self.cursor.fetchall()

            return [{
                'tab_name': row[0],
                'theta': row[1],
                'phi': row[2],
                'amplitude': row[3],
                'phase': row[4],
                'audio_frequency': row[5],
                'content_hash': row[6],
                'checkpoint_count': row[7],
                'state_vector': self._calculate_state_vector(row[1], row[2])
            } for row in results]
        except Exception as e:
            logger.error(f"Error getting all tab states: {str(e)}")
            return []

    def _calculate_state_vector(self, theta: float, phi: float) -> Tuple[complex, complex]:
        """Calculate quantum state vector from Bloch sphere coordinates"""
        return (
            np.cos(theta/2),
            np.exp(1j * phi) * np.sin(theta/2)
        )

    def _calculate_bloch_coordinates(self, state_vector: Tuple[complex, complex]) -> Dict[str, float]:
        """Calculate Bloch sphere coordinates from state vector"""
        alpha, beta = state_vector
        x = 2 * (alpha.conjugate() * beta).real
        y = 2 * (alpha.conjugate() * beta).imag
        z = abs(alpha)**2 - abs(beta)**2
        return {'x': x, 'y': y, 'z': z}

    def get_tab_content(self, tab_name: str) -> Optional[Dict]:
        """Get tab content and layout information"""
        try:
            self.cursor.execute("""
                SELECT layout_template, content_data
                FROM tab_content
                WHERE tab_name = %s
            """, (tab_name,))
            result = self.cursor.fetchone()

            if result:
                return {
                    'layout': json.loads(result[0]),
                    'content': json.loads(result[1])
                }
            return None
        except Exception as e:
            logger.error(f"Error getting tab content: {str(e)}")
            return None

    def get_audio_encoding(self, tab_name: str) -> Optional[Dict]:
        """Get audio encoding parameters for tab state"""
        state = self.get_tab_state(tab_name)
        if not state:
            return None

        return {
            'frequency': state['audio_frequency'],
            'phase': state['phase'],
            'amplitude': state['amplitude'],
            'encoding': self._generate_audio_encoding(state)
        }

    def _generate_audio_encoding(self, state: Dict) -> Dict:
        """Generate audio encoding parameters from state"""
        return {
            'carrier_frequency': state['audio_frequency'],
            'modulation_index': state['amplitude'],
            'phase_shift': state['phase'],
            'coherence_factor': np.abs(np.cos(state['theta']/2))**2
        }

    def __del__(self):
        """Cleanup database connection"""
        if hasattr(self, 'cursor'):
            self.cursor.close()
        if hasattr(self, 'conn'):
            self.conn.close()

# Global instance
tab_state_manager = TabStateManager()