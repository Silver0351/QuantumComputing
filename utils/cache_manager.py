import hashlib
import json
from datetime import datetime
from typing import Any, Dict, Optional
import psycopg2
from psycopg2.extras import Json
import os
import logging

logger = logging.getLogger(__name__)

class CalculationCache:
    def __init__(self):
        """Initialize the calculation cache manager"""
        self.conn = psycopg2.connect(os.environ['DATABASE_URL'])
        self.cursor = self.conn.cursor()

    def generate_hash(self, calculation_type: str, params: Dict[str, Any]) -> str:
        """Generate a unique hash for the calculation parameters"""
        param_str = json.dumps(params, sort_keys=True)
        return hashlib.sha256(f"{calculation_type}:{param_str}".encode()).hexdigest()

    def get_cached_result(self, calculation_type: str, params: Dict[str, Any]) -> Optional[Dict]:
        """Retrieve cached result if it exists"""
        try:
            hash_key = self.generate_hash(calculation_type, params)
            self.cursor.execute(
                "SELECT result FROM calculation_cache WHERE hash_key = %s",
                (hash_key,)
            )
            result = self.cursor.fetchone()
            return result[0] if result else None
        except Exception as e:
            logger.error(f"Error retrieving cached result: {str(e)}")
            return None

    def cache_result(self, calculation_type: str, params: Dict[str, Any], result: Dict) -> bool:
        """Cache a calculation result"""
        try:
            hash_key = self.generate_hash(calculation_type, params)
            self.cursor.execute(
                """
                INSERT INTO calculation_cache (hash_key, calculation_type, input_params, result)
                VALUES (%s, %s, %s, %s)
                ON CONFLICT (hash_key) DO UPDATE
                SET result = EXCLUDED.result, created_at = CURRENT_TIMESTAMP
                """,
                (hash_key, calculation_type, Json(params), Json(result))
            )
            self.conn.commit()
            return True
        except Exception as e:
            logger.error(f"Error caching result: {str(e)}")
            self.conn.rollback()
            return False

    def clear_old_cache(self, days: int = 30) -> bool:
        """Clear cache entries older than specified days"""
        try:
            self.cursor.execute(
                "DELETE FROM calculation_cache WHERE created_at < NOW() - INTERVAL '%s days'",
                (days,)
            )
            self.conn.commit()
            return True
        except Exception as e:
            logger.error(f"Error clearing old cache: {str(e)}")
            self.conn.rollback()
            return False

    def __del__(self):
        """Clean up database connections"""
        try:
            self.cursor.close()
            self.conn.close()
        except:
            pass

# Singleton instance for global use
calculation_cache = CalculationCache()
