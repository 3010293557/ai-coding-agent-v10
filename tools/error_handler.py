"""
Enhanced Error Handling and Recovery
增强错误处理和恢复机制
"""

import traceback
import json
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Callable


@dataclass
class ErrorRecord:
    """Error record with recovery suggestions"""
    error_type: str
    error_message: str
    traceback: str
    timestamp: str
    context: Dict[str, Any] = field(default_factory=dict)
    recovery_suggestions: List[str] = field(default_factory=list)
    severity: str = "error"  # error, warning, critical


class ErrorHandler:
    """Enhanced error handler with recovery strategies"""
    
    def __init__(self, log_path: Optional[Path] = None):
        """
        Initialize error handler
        
        Args:
            log_path: Path to error log file
        """
        self.log_path = log_path or Path(".codex/error_log.json")
        self.error_records: List[ErrorRecord] = []
        self.recovery_strategies: Dict[str, List[Callable]] = {
            "ImportError": [self._suggest_install_package],
            "FileNotFoundError": [self._suggest_create_file, self._suggest_check_path],
            "PermissionError": [self._suggest_check_permissions],
            "TimeoutError": [self._suggest_increase_timeout, self._suggest_retry],
            "ConnectionError": [self._suggest_check_network],
        }
    
    def handle_error(
        self,
        error: Exception,
        context: Optional[Dict] = None
    ) -> ErrorRecord:
        """
        Handle an error and generate recovery suggestions
        
        Args:
            error: The exception to handle
            context: Additional context information
            
        Returns:
            ErrorRecord with suggestions
        """
        error_type = type(error).__name__
        
        # Create error record
        record = ErrorRecord(
            error_type=error_type,
            error_message=str(error),
            traceback=traceback.format_exc(),
            timestamp=datetime.now().isoformat(),
            context=context or {},
            severity=self._determine_severity(error)
        )
        
        # Generate recovery suggestions
        if error_type in self.recovery_strategies:
            for strategy in self.recovery_strategies[error_type]:
                suggestions = strategy(error, context)
                record.recovery_suggestions.extend(suggestions)
        
        # Add common suggestions
        record.recovery_suggestions.extend(self._get_common_suggestions(error))
        
        # Log error
        self.error_records.append(record)
        self._log_error(record)
        
        return record
    
    def _determine_severity(self, error: Exception) -> str:
        """Determine error severity"""
        critical_errors = ["SystemExit", "KeyboardInterrupt", "MemoryError"]
        if type(error).__name__ in critical_errors:
            return "critical"
        return "error"
    
    def _suggest_install_package(
        self,
        error: Exception,
        context: Optional[Dict]
    ) -> List[str]:
        """Suggest installing missing package"""
        suggestions = []
        message = str(error)
        
        # Extract package name from ImportError
        if "No module named" in message:
            package = message.split("'")[-2] if "'" in message else "unknown"
            suggestions.append(f"Install missing package: pip install {package}")
            suggestions.append(f"Or with pip: pip install {package} --user")
        
        return suggestions
    
    def _suggest_create_file(
        self,
        error: Exception,
        context: Optional[Dict]
    ) -> List[str]:
        """Suggest creating missing file"""
        suggestions = []
        message = str(error)
        
        if "No such file or directory" in message:
            file_path = message.split("'")[1] if "'" in message else "unknown"
            suggestions.append(f"Create missing file: {file_path}")
            suggestions.append(f"Or ensure the file path is correct")
        
        return suggestions
    
    def _suggest_check_path(
        self,
        error: Exception,
        context: Optional[Dict]
    ) -> List[str]:
        """Suggest checking file path"""
        suggestions = []
        
        if context and "path" in context:
            suggestions.append(f"Verify the file path exists: {context['path']}")
            suggestions.append("Check for typos in the file path")
        
        return suggestions
    
    def _suggest_check_permissions(
        self,
        error: Exception,
        context: Optional[Dict]
    ) -> List[str]:
        """Suggest checking file permissions"""
        return [
            "Check file/directory permissions",
            "Ensure you have write access to the target location",
            "Try running with appropriate permissions (e.g., sudo/Administrator)"
        ]
    
    def _suggest_increase_timeout(
        self,
        error: Exception,
        context: Optional[Dict]
    ) -> List[str]:
        """Suggest increasing timeout"""
        return [
            "Increase the timeout value",
            "Check if the operation is taking longer than expected",
            "Consider breaking down the operation into smaller chunks"
        ]
    
    def _suggest_retry(
        self,
        error: Exception,
        context: Optional[Dict]
    ) -> List[str]:
        """Suggest retrying the operation"""
        return [
            "Retry the operation",
            "Implement exponential backoff for retries",
            "Check if the issue is transient"
        ]
    
    def _suggest_check_network(
        self,
        error: Exception,
        context: Optional[Dict]
    ) -> List[str]:
        """Suggest checking network connection"""
        return [
            "Check your internet connection",
            "Verify the URL or endpoint is correct",
            "Check firewall or proxy settings"
        ]
    
    def _get_common_suggestions(self, error: Exception) -> List[str]:
        """Get common recovery suggestions"""
        suggestions = [
            "Check the error traceback for more details",
            "Review the error context for additional information"
        ]
        
        error_type = type(error).__name__
        
        if error_type == "AssertionError":
            suggestions.append("Review the assertion condition")
        elif error_type == "ValueError":
            suggestions.append("Check the input values are valid")
        elif error_type == "KeyError":
            suggestions.append("Verify the key exists in the dictionary")
        elif error_type == "TypeError":
            suggestions.append("Check data types match expectations")
        
        return suggestions
    
    def _log_error(self, record: ErrorRecord):
        """Log error to file"""
        try:
            with open(self.log_path, "a", encoding="utf-8") as f:
                json.dump({
                    "error_type": record.error_type,
                    "error_message": record.error_message,
                    "traceback": record.traceback,
                    "timestamp": record.timestamp,
                    "context": record.context,
                    "recovery_suggestions": record.recovery_suggestions,
                    "severity": record.severity
                }, f, ensure_ascii=False, indent=2)
                f.write("\n")
        except Exception as e:
            print(f"Warning: Failed to log error: {e}")
    
    def get_error_summary(self) -> Dict[str, Any]:
        """Get error summary statistics"""
        if not self.error_records:
            return {}
        
        summary = {
            "total_errors": len(self.error_records),
            "by_type": {},
            "by_severity": {},
            "recent_errors": []
        }
        
        # Count by type
        for record in self.error_records:
            summary["by_type"][record.error_type] = \
                summary["by_type"].get(record.error_type, 0) + 1
            summary["by_severity"][record.severity] = \
                summary["by_severity"].get(record.severity, 0) + 1
        
        # Recent errors (last 5)
        summary["recent_errors"] = [
            {
                "type": r.error_type,
                "message": r.error_message,
                "timestamp": r.timestamp
            }
            for r in self.error_records[-5:]
        ]
        
        return summary


# Global instance
_error_handler: Optional[ErrorHandler] = None


def get_error_handler() -> ErrorHandler:
    """Get global error handler instance"""
    global _error_handler
    if _error_handler is None:
        _error_handler = ErrorHandler()
    return _error_handler


# Decorator for automatic error handling
def handle_errors(context: Optional[Dict] = None):
    """
    Decorator to automatically handle errors
    
    Usage:
        @handle_errors({"operation": "test"})
        def my_function():
            # may raise errors
            pass
    """
    def decorator(func):
        def wrapper(*args, **kwargs):
            try:
                return func(*args, **kwargs)
            except Exception as e:
                handler = get_error_handler()
                record = handler.handle_error(e, context)
                
                print(f"\n❌ Error occurred: {record.error_type}")
                print(f"Message: {record.error_message}")
                print(f"\nRecovery suggestions:")
                for i, suggestion in enumerate(record.recovery_suggestions, 1):
                    print(f"  {i}. {suggestion}")
                
                raise
        
        return wrapper
    return decorator


if __name__ == "__main__":
    # Demo
    handler = ErrorHandler()
    
    try:
        # Simulate an import error
        import nonexistent_module
    except ImportError as e:
        record = handler.handle_error(e, {"operation": "demo"})
        print(f"\nError Type: {record.error_type}")
        print(f"Suggestions: {record.recovery_suggestions}")
