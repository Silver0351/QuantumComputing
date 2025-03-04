"""Manages tab states using Bloch sphere representation and audio encoding"""
import numpy as np
import psycopg2
import json
import os
import hashlib
from typing import Dict, Optional, Tuple, List
import logging
import time
from datetime import datetime

logger = logging.getLogger(__name__)

class TabStateManager:
    def __init__(self):
        """Initialize database connection and state management"""
        self.db_url = os.environ.get('DATABASE_URL')
        self._init_db_connection()
        self.cache = {}
        self.last_sync = datetime.now()
        self.sync_interval = 60  # seconds

    def _init_db_connection(self):
        """Initialize database connection with error handling"""
        try:
            self.conn = psycopg2.connect(self.db_url)
            self.cursor = self.conn.cursor()
            logger.info("Database connection established")

            # Create tables if they don't exist
            self._ensure_tables_exist()
        except Exception as e:
            logger.error(f"Database connection failed: {str(e)}")
            raise

    def _ensure_tables_exist(self):
        """Ensure all required tables exist"""
        try:
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS tab_quantum_states (
                    tab_name VARCHAR(255) PRIMARY KEY,
                    theta FLOAT,
                    phi FLOAT,
                    amplitude FLOAT,
                    phase FLOAT,
                    audio_frequency FLOAT,
                    content_hash VARCHAR(64),
                    last_updated TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS tab_checkpoints (
                    id SERIAL PRIMARY KEY,
                    tab_name VARCHAR(255),
                    state_vector JSONB,
                    static_component JSONB,
                    dynamic_component JSONB,
                    checkpoint_hash VARCHAR(64),
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            """)

            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS tab_cache (
                    cache_key VARCHAR(255) PRIMARY KEY,
                    cache_data JSONB,
                    last_accessed TIMESTAMP,
                    expiry TIMESTAMP
                )
            """)

            self.conn.commit()
            logger.info("Database tables verified")
        except Exception as e:
            logger.error(f"Failed to create tables: {str(e)}")
            self.conn.rollback()
            raise

    def initialize_tab_state(self, tab_name: str) -> bool:
        """Initialize or reset tab state with quantum parameters"""
        try:
            # Generate initial quantum state parameters
            initial_state = {
                'theta': np.pi/4,
                'phi': np.pi/3,
                'amplitude': 0.999,
                'phase': 0.0,
                'audio_frequency': 440.0,
                'content_hash': self._generate_content_hash(tab_name)
            }

            # Store in database
            self.cursor.execute("""
                INSERT INTO tab_quantum_states 
                (tab_name, theta, phi, amplitude, phase, audio_frequency, content_hash)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (tab_name) DO UPDATE SET
                theta = EXCLUDED.theta,
                phi = EXCLUDED.phi,
                amplitude = EXCLUDED.amplitude,
                phase = EXCLUDED.phase,
                audio_frequency = EXCLUDED.audio_frequency,
                content_hash = EXCLUDED.content_hash,
                last_updated = CURRENT_TIMESTAMP
            """, (
                tab_name,
                initial_state['theta'],
                initial_state['phi'],
                initial_state['amplitude'],
                initial_state['phase'],
                initial_state['audio_frequency'],
                initial_state['content_hash']
            ))

            # Update cache
            self.cache[tab_name] = {
                'state': initial_state,
                'last_updated': datetime.now()
            }

            self.conn.commit()
            logger.info(f"Initialized quantum state for tab: {tab_name}")
            return True
        except Exception as e:
            logger.error(f"Failed to initialize tab state: {str(e)}")
            self.conn.rollback()
            return False

    def get_tab_state(self, tab_name: str) -> Optional[Dict]:
        """Get quantum state representation of a tab with caching"""
        try:
            # Check cache first
            if tab_name in self.cache:
                cache_entry = self.cache[tab_name]
                if (datetime.now() - cache_entry['last_updated']).seconds < self.sync_interval:
                    return cache_entry['state']

            # Query database
            self.cursor.execute("""
                SELECT theta, phi, amplitude, phase, audio_frequency, content_hash
                FROM tab_quantum_states 
                WHERE tab_name = %s
            """, (tab_name,))
            result = self.cursor.fetchone()

            if result:
                state_vector = self._calculate_state_vector(result[0], result[1])
                state = {
                    'theta': result[0],
                    'phi': result[1],
                    'amplitude': result[2],
                    'phase': result[3],
                    'audio_frequency': result[4],
                    'content_hash': result[5],
                    'state_vector': state_vector,
                    'bloch_coordinates': self._calculate_bloch_coordinates(state_vector)
                }

                # Update cache
                self.cache[tab_name] = {
                    'state': state,
                    'last_updated': datetime.now()
                }

                return state
            return None
        except Exception as e:
            logger.error(f"Error getting tab state: {str(e)}")
            return None

    def synchronize_states(self):
        """Synchronize all tab states and clean up expired cache entries"""
        try:
            current_time = datetime.now()

            # Clean up expired cache entries
            expired_keys = [
                key for key, entry in self.cache.items()
                if (current_time - entry['last_updated']).seconds > self.sync_interval
            ]
            for key in expired_keys:
                del self.cache[key]

            # Update last sync time
            self.last_sync = current_time
            logger.info("Tab states synchronized successfully")
        except Exception as e:
            logger.error(f"Failed to synchronize states: {str(e)}")

    def _generate_content_hash(self, tab_name: str) -> str:
        """Generate unique hash for tab content"""
        return hashlib.sha256(f"{tab_name}_{time.time()}".encode()).hexdigest()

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