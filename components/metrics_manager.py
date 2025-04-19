"""Real-time system metrics manager"""
import logging
import time
import json
from typing import Dict, Optional, List, Tuple, Any
from datetime import datetime

import psutil
import numpy as np
import psycopg2

logger = logging.getLogger(__name__)

class MetricsManager:
    """Manages real-time system metrics collection and analysis"""

    def __init__(self):
        self.last_update = datetime.now()
        self.update_interval = 1  # seconds
        self.db_url = self._get_database_url()
        self._init_db_connection()

    def _get_database_url(self) -> Optional[str]:
        """Get database URL from environment"""
        import os
        return os.environ.get('DATABASE_URL')

    def _init_db_connection(self):
        """Initialize database connection"""
        if self.db_url is None:
            logger.warning("No DATABASE_URL environment variable found")
            self.conn = None
            self.cursor = None
            return
            
        try:
            self.conn = psycopg2.connect(self.db_url)
            self.cursor = self.conn.cursor()
        except Exception as e:
            logger.error(f"Database connection failed: {str(e)}")
            # Don't raise, just set conn and cursor to None
            self.conn = None
            self.cursor = None

    def get_quantum_metrics(self) -> Dict:
        """Get quantum-specific performance metrics"""
        try:
            # Get base system metrics
            cpu_percent = psutil.cpu_percent(interval=0.1)
            memory = psutil.virtual_memory()

            # Calculate quantum-specific metrics based on system load
            coherence = max(0.8, 1.0 - (cpu_percent / 200.0))
            cache_efficiency = max(0.9, 1.0 - (memory.percent / 200.0))

            # Add simulated quantum noise for tensor stability
            tensor_stability = 0.999 - np.random.uniform(0, 0.002)
            state_fidelity = 0.997 - np.random.uniform(0, 0.003)

            return {
                'coherence': coherence,
                'cache_efficiency': cache_efficiency,
                'tensor_stability': tensor_stability,
                'quantum_state_fidelity': state_fidelity
            }
        except Exception as e:
            logger.error(f"Error getting quantum metrics: {e}")
            return {}

    def get_system_metrics(self) -> Dict:
        """Get comprehensive system metrics"""
        try:
            # Get CPU stats
            cpu_percent = psutil.cpu_percent(interval=0.1)
            cpu_freq = psutil.cpu_freq()
            cpu_freq_current = cpu_freq.current if cpu_freq else 0

            # Get memory stats
            memory = psutil.virtual_memory()

            # Get disk stats
            disk = psutil.disk_usage('/')

            # Get network I/O stats
            network = psutil.net_io_counters()

            # Get quantum metrics
            quantum_metrics = self.get_quantum_metrics()

            # Combine metrics
            current_metrics = {
                'system': {
                    'cpu': {
                        'percent': cpu_percent,
                        'frequency': cpu_freq_current,
                        'cores': psutil.cpu_count()
                    },
                    'memory': {
                        'percent': memory.percent,
                        'used': memory.used,
                        'total': memory.total,
                    },
                    'disk': {
                        'percent': disk.percent,
                        'used': disk.used,
                        'total': disk.total
                    },
                    'network': {
                        'bytes_sent': network.bytes_sent,
                        'bytes_recv': network.bytes_recv,
                        'packets_sent': network.packets_sent,
                        'packets_recv': network.packets_recv,
                    },
                },
                'quantum': quantum_metrics,
                'timestamp': datetime.now().isoformat()
            }

            # Store metrics in database
            self.store_metrics_history(current_metrics)

            return current_metrics
        except Exception as e:
            logger.error(f"Error getting system metrics: {e}")
            return {}

    def _ensure_connection(self) -> bool:
        """Ensure database connection is active, reconnect if needed"""
        if self.conn is None or self.cursor is None:
            try:
                self._init_db_connection()
                return self.conn is not None and self.cursor is not None
            except Exception as e:
                logger.error(f"Failed to reconnect to database: {e}")
                return False
                
        # Check if connection is still alive
        try:
            self.cursor.execute("SELECT 1")
            return True
        except Exception:
            # Connection is dead, try to reconnect
            try:
                self.conn.close()  # Close the dead connection
            except:
                pass  # Ignore errors when closing
                
            try:
                self._init_db_connection()
                return self.conn is not None and self.cursor is not None
            except Exception as e:
                logger.error(f"Failed to reconnect to database: {e}")
                return False
    
    def store_metrics_history(self, metrics: Dict):
        """Store metrics in database"""
        if not self._ensure_connection() or self.cursor is None or self.conn is None:
            logger.error("Cannot store metrics: No database connection")
            return
            
        try:
            self.cursor.execute("""
                INSERT INTO system_metrics_history 
                (cpu_percent, memory_percent, disk_usage, network_io, quantum_metrics, raw_metrics)
                VALUES (%s, %s, %s, %s, %s, %s)
            """, (
                metrics['system']['cpu']['percent'],
                metrics['system']['memory']['percent'],
                metrics['system']['disk']['percent'],
                json.dumps(metrics['system']['network']),
                json.dumps(metrics['quantum']),
                json.dumps(metrics)
            ))
            self.conn.commit()
        except Exception as e:
            logger.error(f"Error storing metrics history: {e}")
            try:
                if self.conn:
                    self.conn.rollback()
            except:
                pass  # Ignore rollback errors

    def get_metrics_summary(self) -> Dict:
        """Get summarized metrics for dashboard display"""
        try:
            current = self.get_system_metrics()
            if not current:
                return {}

            # Define thresholds for status colors
            cpu_threshold = {'normal': 70, 'high': 85}
            memory_threshold = {'normal': 75, 'high': 90}
            quantum_threshold = {'optimal': 0.95, 'normal': 0.90}

            return {
                'CPU Load': {
                    'value': f"{current['system']['cpu']['percent']}%",
                    'status': 'normal' if current['system']['cpu']['percent'] < cpu_threshold['normal']
                             else 'degraded' if current['system']['cpu']['percent'] < cpu_threshold['high']
                             else 'critical'
                },
                'Memory Usage': {
                    'value': f"{current['system']['memory']['percent']}%",
                    'status': 'normal' if current['system']['memory']['percent'] < memory_threshold['normal']
                             else 'degraded' if current['system']['memory']['percent'] < memory_threshold['high']
                             else 'critical'
                },
                'Quantum Coherence': {
                    'value': f"{current['quantum']['coherence']:.3f}",
                    'status': 'optimal' if current['quantum']['coherence'] > quantum_threshold['optimal']
                             else 'normal' if current['quantum']['coherence'] > quantum_threshold['normal']
                             else 'degraded'
                },
                'Tensor Stability': {
                    'value': f"{current['quantum']['tensor_stability']:.3f}",
                    'status': 'optimal' if current['quantum']['tensor_stability'] > quantum_threshold['optimal']
                             else 'normal' if current['quantum']['tensor_stability'] > quantum_threshold['normal']
                             else 'degraded'
                },
                'last_update': self.last_update.strftime('%H:%M:%S')
            }
        except Exception as e:
            logger.error(f"Error getting metrics summary: {e}")
            return {}

    def get_historical_metrics(self, hours: int = 1) -> Dict:
        """Get historical metrics for trending"""
        if not self._ensure_connection() or self.cursor is None:
            logger.error("Cannot get historical metrics: No database connection")
            return {}
            
        try:
            self.cursor.execute("""
                SELECT timestamp, cpu_percent, memory_percent, quantum_metrics
                FROM system_metrics_history
                WHERE timestamp > NOW() - INTERVAL '%s hours'
                ORDER BY timestamp DESC
            """, (hours,))

            results = self.cursor.fetchall()

            return {
                'timestamps': [r[0] for r in results],
                'cpu': [r[1] for r in results],
                'memory': [r[2] for r in results],
                'quantum': [r[3] for r in results]
            }
        except Exception as e:
            logger.error(f"Error getting historical metrics: {e}")
            return {}
            
    # Custom metrics methods for the application interface
    def update_metric(self, name: str, value: float, status: str = "normal"):
        """Update a specific application metric"""
        if not hasattr(self, '_custom_metrics'):
            self._custom_metrics = {}
            
        self._custom_metrics[name] = {
            'value': value,
            'status': status,
            'timestamp': datetime.now()
        }
        
    def get_metric_value(self, name: str) -> float:
        """Get the value of a specific metric"""
        if not hasattr(self, '_custom_metrics') or name not in self._custom_metrics:
            return 0.0
            
        return self._custom_metrics[name]['value']
        
    def get_metric_status(self, name: str) -> str:
        """Get the status of a specific metric"""
        if not hasattr(self, '_custom_metrics') or name not in self._custom_metrics:
            return "normal"
            
        return self._custom_metrics[name]['status']
        
    def get_all_custom_metrics(self) -> Dict:
        """Get all custom metrics"""
        if not hasattr(self, '_custom_metrics'):
            self._custom_metrics = {}
            
        return self._custom_metrics