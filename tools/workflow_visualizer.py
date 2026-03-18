"""
Workflow Visualization Tool
工作流可视化工具
"""

from typing import Dict, List, Optional
from dataclasses import dataclass
from datetime import datetime


@dataclass
class WorkflowStep:
    """Workflow step"""
    id: str
    name: str
    description: str
    status: str = "pending"  # pending, in_progress, completed, failed
    dependencies: List[str] = None
    start_time: Optional[str] = None
    end_time: Optional[str] = None
    metadata: Dict = None


class WorkflowVisualizer:
    """Workflow visualization generator"""
    
    def __init__(self):
        self.steps: List[WorkflowStep] = []
    
    def add_step(
        self,
        id: str,
        name: str,
        description: str,
        dependencies: Optional[List[str]] = None
    ) -> WorkflowStep:
        """Add a workflow step"""
        step = WorkflowStep(
            id=id,
            name=name,
            description=description,
            dependencies=dependencies or []
        )
        self.steps.append(step)
        return step
    
    def generate_mermaid(self) -> str:
        """Generate Mermaid diagram"""
        lines = [
            "graph TD",
            "    %% Workflow Visualization",
            "    %% Generated at: " + datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            ""
        ]
        
        # Define nodes
        for step in self.steps:
            color = self._get_status_color(step.status)
            lines.append(f"    {step.id}[{step.name}]:::{color}")
        
        # Define edges (dependencies)
        for step in self.steps:
            for dep_id in step.dependencies:
                lines.append(f"    {dep_id} --> {step.id}")
        
        # Define styles
        lines.append("")
        lines.append("    %% Status colors")
        lines.append("    classDef pending fill:#f9f9f9,stroke:#999,stroke-width:2px")
        lines.append("    classDef in_progress fill:#e3f2fd,stroke:#2196f3,stroke-width:2px")
        lines.append("    classDef completed fill:#e8f5e9,stroke:#4caf50,stroke-width:2px")
        lines.append("    classDef failed fill:#ffebee,stroke:#f44336,stroke-width:2px")
        
        return "\n".join(lines)
    
    def generate_ascii_flowchart(self) -> str:
        """Generate ASCII flowchart"""
        if not self.steps:
            return "No steps defined"
        
        lines = [
            "=" * 60,
            "  WORKFLOW VISUALIZATION",
            "=" * 60,
            ""
        ]
        
        for i, step in enumerate(self.steps, 1):
            status_icon = self._get_status_icon(step.status)
            lines.append(f"{status_icon} {i}. {step.name}")
            lines.append(f"   {step.description}")
            
            if step.dependencies:
                lines.append(f"   Dependencies: {', '.join(step.dependencies)}")
            
            if step.start_time:
                lines.append(f"   Started: {step.start_time}")
            
            if step.end_time:
                lines.append(f"   Ended: {step.end_time}")
            
            lines.append("")
        
        return "\n".join(lines)
    
    def _get_status_color(self, status: str) -> str:
        """Get color for status"""
        colors = {
            "pending": "pending",
            "in_progress": "in_progress",
            "completed": "completed",
            "failed": "failed"
        }
        return colors.get(status, "pending")
    
    def _get_status_icon(self, status: str) -> str:
        """Get icon for status"""
        icons = {
            "pending": "⏳",
            "in_progress": "🔄",
            "completed": "✅",
            "failed": "❌"
        }
        return icons.get(status, "⏳")


# Convenience function
def visualize_workflow(steps: List[Dict]) -> str:
    """
    Convenience function to visualize a workflow
    
    Args:
        steps: List of step dictionaries
        
    Returns:
        ASCII flowchart
    """
    viz = WorkflowVisualizer()
    
    for step_data in steps:
        viz.add_step(
            id=step_data.get("id", f"step_{len(viz.steps)}"),
            name=step_data.get("name", "Unnamed Step"),
            description=step_data.get("description", ""),
            dependencies=step_data.get("dependencies", [])
        )
    
    return viz.generate_ascii_flowchart()


if __name__ == "__main__":
    # Demo
    viz = WorkflowVisualizer()
    
    viz.add_step("analyze", "Analyze Task", "Understand the task requirements")
    viz.add_step("search", "Search Code", "Find relevant code files", ["analyze"])
    viz.add_step("modify", "Modify Code", "Implement the changes", ["search"])
    viz.add_step("test", "Run Tests", "Verify the changes", ["modify"])
    viz.add_step("commit", "Commit Changes", "Commit to git", ["test"])
    
    print("ASCII Flowchart:")
    print(viz.generate_ascii_flowchart())
    
    print("\n\nMermaid Diagram:")
    print(viz.generate_mermaid())
