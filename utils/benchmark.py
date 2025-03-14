import time
import logging
from typing import Dict, List, Optional
from .system_monitor import system_monitor

logger = logging.getLogger(__name__)

class BenchmarkManager:
    """Manages system benchmarking using bottom metrics"""

    def __init__(self):
        self.metrics_history: List[Dict] = []
        self.is_benchmarking = False
        self.start_time: Optional[float] = None

    def start_benchmark(self) -> bool:
        """Start system monitoring and benchmarking"""
        if not system_monitor.start_monitoring():
            logger.error("Failed to start system monitoring")
            return False

        self.metrics_history = []
        self.is_benchmarking = True
        self.start_time = time.time()
        return True

    def collect_metrics(self):
        """Collect current metrics if benchmarking is active"""
        if self.is_benchmarking:
            metrics = system_monitor.get_metrics()
            if metrics:
                self.metrics_history.append(metrics)

    def stop_benchmark(self) -> Dict:
        """Stop benchmarking and return summary"""
        self.is_benchmarking = False
        system_monitor.stop_monitoring()

        if not self.metrics_history:
            return {
                'error': 'No metrics collected during benchmark'
            }

        # Calculate summary statistics
        cpu_values = [m['cpu_usage'] for m in self.metrics_history]
        mem_values = [m['memory_used'] for m in self.metrics_history]

        summary = {
            'duration': time.time() - (self.start_time or 0),
            'cpu': {
                'avg': sum(cpu_values) / len(cpu_values),
                'max': max(cpu_values),
                'min': min(cpu_values)
            },
            'memory': {
                'avg': sum(mem_values) / len(mem_values),
                'max': max(mem_values),
                'min': min(mem_values)
            },
            'samples': len(self.metrics_history)
        }

        self.metrics_history = []
        self.start_time = None
        return summary

# Global instance
benchmark_manager = BenchmarkManager()