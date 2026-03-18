"""
Performance Monitoring Tool
性能监控工具
"""

import time
import json
import psutil
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional
from contextlib import contextmanager


@dataclass
class PerformanceMetric:
    """Single performance metric"""
    name: str
    value: float
    unit: str
    timestamp: str
    metadata: Dict[str, Any] = field(default_factory=dict)


class PerformanceMonitor:
    """Performance monitoring system"""
    
    def __init__(self, log_path: Optional[Path] = None):
        """
        Initialize performance monitor
        
        Args:
            log_path: Path to performance log file
        """
        self.log_path = log_path or Path(".codex/performance.log")
        self.metrics: List[PerformanceMetric] = []
        self.process = psutil.Process()
    
    @contextmanager
    def measure(self, metric_name: str, metadata: Optional[Dict] = None):
        """
        Context manager to measure execution time
        
        Args:
            metric_name: Name of the metric
            metadata: Optional metadata
            
        Usage:
            with monitor.measure("task_execution"):
                # do something
        """
        start_time = time.time()
        start_cpu = self.process.cpu_percent()
        start_mem = self.process.memory_info().rss / 1024 / 1024  # MB
        
        try:
            yield
        finally:
            end_time = time.time()
            end_cpu = self.process.cpu_percent()
            end_mem = self.process.memory_info().rss / 1024 / 1024
            
            execution_time = end_time - start_time
            cpu_delta = end_cpu - start_cpu
            mem_delta = end_mem - start_mem
            
            self.record_metric(
                PerformanceMetric(
                    name=f"{metric_name}_time",
                    value=execution_time,
                    unit="seconds",
                    timestamp=datetime.now().isoformat(),
                    metadata=metadata or {}
                )
            )
            
            self.record_metric(
                PerformanceMetric(
                    name=f"{metric_name}_cpu",
                    value=cpu_delta,
                    unit="percent",
                    timestamp=datetime.now().isoformat(),
                    metadata=metadata or {}
                )
            )
            
            self.record_metric(
                PerformanceMetric(
                    name=f"{metric_name}_memory",
                    value=mem_delta,
                    unit="MB",
                    timestamp=datetime.now().isoformat(),
                    metadata=metadata or {}
                )
            )
    
    def record_metric(self, metric: PerformanceMetric):
        """Record a performance metric"""
        self.metrics.append(metric)
        self._log_metric(metric)
    
    def _log_metric(self, metric: PerformanceMetric):
        """Log metric to file"""
        try:
            log_entry = {
                "name": metric.name,
                "value": metric.value,
                "unit": metric.unit,
                "timestamp": metric.timestamp,
                "metadata": metric.metadata
            }
            
            with open(self.log_path, "a", encoding="utf-8") as f:
                f.write(json.dumps(log_entry, ensure_ascii=False) + "\n")
        except Exception as e:
            print(f"Warning: Failed to log metric: {e}")
    
    def get_statistics(self) -> Dict[str, Any]:
        """Get performance statistics"""
        if not self.metrics:
            return {}
        
        stats = {}
        
        # Group by metric name
        grouped: Dict[str, List[PerformanceMetric]] = {}
        for metric in self.metrics:
            if metric.name not in grouped:
                grouped[metric.name] = []
            grouped[metric.name].append(metric)
        
        # Calculate statistics for each group
        for name, metrics in grouped.items():
            values = [m.value for m in metrics]
            stats[name] = {
                "count": len(values),
                "min": min(values),
                "max": max(values),
                "avg": sum(values) / len(values),
                "unit": metrics[0].unit
            }
        
        return stats
    
    def generate_report(self, output_path: Optional[Path] = None) -> str:
        """Generate performance report"""
        if output_path is None:
            output_path = Path(f".codex/performance_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        
        stats = self.get_statistics()
        
        report = {
            "generated_at": datetime.now().isoformat(),
            "total_metrics": len(self.metrics),
            "statistics": stats,
            "system_info": {
                "cpu_count": psutil.cpu_count(),
                "total_memory_gb": psutil.virtual_memory().total / 1024 / 1024 / 1024
            }
        }
        
        with open(output_path, "w", encoding="utf-8") as f:
            json.dump(report, f, ensure_ascii=False, indent=2)
        
        return str(output_path)


# Global instance
_monitor: Optional[PerformanceMonitor] = None


def get_monitor() -> PerformanceMonitor:
    """Get global performance monitor instance"""
    global _monitor
    if _monitor is None:
        _monitor = PerformanceMonitor()
    return _monitor


if __name__ == "__main__":
    # Demo
    monitor = PerformanceMonitor()
    
    with monitor.measure("test_operation", {"test": "demo"}):
        time.sleep(0.5)
    
    stats = monitor.get_statistics()
    print("Performance Statistics:")
    print(json.dumps(stats, indent=2))
