import subprocess
import json
import threading
import time
import logging
from typing import Dict, Optional

logger = logging.getLogger(__name__)

class SystemMonitor:
    """System monitoring using Bottom"""
    def __init__(self):
        self.process: Optional[subprocess.Popen] = None
        self.monitoring_thread: Optional[threading.Thread] = None
        self.running = False
        self.metrics: Dict = {}
        self.last_update = time.time()

    def start_monitoring(self):
        """Start the bottom monitoring process"""
        try:
            # Use bottom in JSON mode for real-time monitoring
            self.process = subprocess.Popen(
                ['bottom', '--json'], 
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE
            )
            logger.info("Started Bottom monitoring process")
            self.running = True
            self.monitoring_thread = threading.Thread(target=self._monitor_loop)
            self.monitoring_thread.daemon = True
            self.monitoring_thread.start()
            return True

        except FileNotFoundError:
            logger.error("Bottom is not available on the system")
            return False

    def _monitor_loop(self):
        """Main monitoring loop"""
        while self.running and self.process:
            try:
                output = self.process.stdout.readline()
                if output:
                    try:
                        data = json.loads(output.decode('utf-8'))
                        self.metrics = {
                            'cpu_usage': data.get('cpu', {}).get('total', 0),
                            'memory_used': data.get('mem', {}).get('used', 0),
                            'memory_total': data.get('mem', {}).get('total', 0),
                            'swap_used': data.get('swap', {}).get('used', 0),
                            'processes': len(data.get('processes', [])),
                            'timestamp': time.time(),
                            'quantum_load': self._calculate_quantum_load(data),
                            'cache_efficiency': self._calculate_cache_efficiency(data)
                        }
                        self.last_update = time.time()
                        logger.debug(f"Updated metrics: {self.metrics}")
                    except json.JSONDecodeError:
                        logger.warning("Failed to parse monitoring data")
            except Exception as e:
                logger.error(f"Error in monitoring loop: {str(e)}")
                break

    def _calculate_quantum_load(self, data: Dict) -> float:
        """Calculate quantum processing load from system metrics"""
        cpu_usage = data.get('cpu', {}).get('total', 0)
        mem_usage = data.get('mem', {}).get('used', 0) / data.get('mem', {}).get('total', 1)
        return (cpu_usage * 0.6 + mem_usage * 0.4) / 100.0

    def _calculate_cache_efficiency(self, data: Dict) -> float:
        """Calculate cache efficiency based on memory metrics"""
        cache = data.get('mem', {}).get('cached', 0)
        total = data.get('mem', {}).get('total', 1)
        return min(1.0, cache / total)

    def get_metrics(self) -> Dict:
        """Get current system metrics"""
        metrics = self.metrics.copy()
        # Add time since last update
        metrics['staleness'] = time.time() - self.last_update
        return metrics

    def stop_monitoring(self):
        """Stop the monitoring process"""
        self.running = False
        if self.process:
            self.process.terminate()
            self.process = None
        if self.monitoring_thread:
            self.monitoring_thread.join(timeout=1)
            self.monitoring_thread = None
        logger.info("Stopped Bottom monitoring process")

# Global instance
system_monitor = SystemMonitor()