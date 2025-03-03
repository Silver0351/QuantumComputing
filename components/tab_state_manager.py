"""Tab state manager with JSON content handling"""
import psycopg2
import json
import os
import logging
from typing import Dict, Optional, List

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
        """Get complete state information for a tab"""
        try:
            self.cursor.execute("""
                SELECT 
                    content,
                    type,
                    active,
                    position,
                    metadata,
                    updated_at
                FROM tab_states 
                WHERE tab_name = %s AND active = true
            """, (tab_name,))
            result = self.cursor.fetchone()

            if result:
                content = json.loads(result[0])
                return {
                    'tab_name': tab_name,
                    'content': content,
                    'type': result[1],
                    'active': result[2],
                    'position': result[3],
                    'metadata': result[4],
                    'updated_at': result[5],
                    'capabilities': content.get('capabilities', {}),
                    'mathematical_basis': content.get('mathematical_basis', {})
                }
            return None
        except Exception as e:
            logger.error(f"Error getting tab state: {str(e)}")
            return None

    def get_all_tab_states(self) -> List[Dict]:
        """Get all active tab states"""
        try:
            self.cursor.execute("""
                SELECT 
                    tab_name,
                    content,
                    type,
                    active,
                    position,
                    metadata,
                    updated_at
                FROM tab_states
                WHERE active = true
                ORDER BY position
            """)
            results = self.cursor.fetchall()

            return [{
                'tab_name': row[0],
                'content': json.loads(row[1]),
                'type': row[2],
                'active': row[3],
                'position': row[4],
                'metadata': row[5],
                'updated_at': row[6]
            } for row in results]
        except Exception as e:
            logger.error(f"Error getting all tab states: {str(e)}")
            return []

    def get_tab_position(self, tab_name: str) -> Optional[int]:
        """Get tab's position in navigation"""
        try:
            self.cursor.execute("""
                SELECT position
                FROM tab_states
                WHERE tab_name = %s AND active = true
            """, (tab_name,))
            result = self.cursor.fetchone()
            return result[0] if result else None
        except Exception as e:
            logger.error(f"Error getting tab position: {str(e)}")
            return None

    def get_tab_metadata(self, tab_name: str) -> Optional[Dict]:
        """Get tab's metadata"""
        try:
            self.cursor.execute("""
                SELECT metadata
                FROM tab_states
                WHERE tab_name = %s AND active = true
            """, (tab_name,))
            result = self.cursor.fetchone()
            return json.loads(result[0]) if result and result[0] else None #Added json.loads and null check.
        except Exception as e:
            logger.error(f"Error getting tab metadata: {str(e)}")
            return None

    def __del__(self):
        """Cleanup database connection"""
        if hasattr(self, 'cursor'):
            self.cursor.close()
        if hasattr(self, 'conn'):
            self.conn.close()

# Global instance
tab_state_manager = TabStateManager()