"""
Enhanced Context Builder with Intelligent Selection
智能上下文构建器 - 支持重要性评分和压缩
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

try:
    from tools.enhanced_memory_store import get_memory_store, MemoryEntry
    ENHANCED_MEMORY_AVAILABLE = True
except ImportError:
    ENHANCED_MEMORY_AVAILABLE = False

try:
    from tools.git_analyzer import read_recent_commits
    GIT_ANALYZER_AVAILABLE = True
except ImportError:
    GIT_ANALYZER_AVAILABLE = False

try:
    from tools.vector_index import build_index, save_index, tokenize
    from tools.vector_search import search_index
    VECTOR_INDEX_AVAILABLE = True
except ImportError:
    VECTOR_INDEX_AVAILABLE = False


@dataclass
class ContextItem:
    """Context item with importance score"""
    content: str
    source: str  # memory, git, vector, code
    score: float  # 0.0 to 1.0
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def __len__(self) -> int:
        return len(self.content)


@dataclass
class EnhancedContext:
    """Enhanced context with multiple sources"""
    task: str
    keywords: List[str]
    items: List[ContextItem] = field(default_factory=list)
    total_length: int = 0
    max_length: int = 10000  # 10KB default
    metadata: Dict[str, Any] = field(default_factory=dict)
    
    def add_item(self, item: ContextItem) -> bool:
        """
        Add item to context if within length limit
        
        Returns:
            True if added, False if exceeds limit
        """
        if self.total_length + len(item) > self.max_length:
            return False
        
        self.items.append(item)
        self.total_length += len(item)
        return True
    
    def add_items(self, items: List[ContextItem]) -> int:
        """
        Add multiple items, return number added
        
        Returns:
            Number of items actually added
        """
        added = 0
        for item in items:
            if self.add_item(item):
                added += 1
            else:
                break
        return added
    
    def sort_by_score(self, reverse: bool = True):
        """Sort items by importance score"""
        self.items.sort(key=lambda x: x.score, reverse=reverse)
    
    def compress(self, target_length: int) -> str:
        """
        Compress context to target length
        
        Args:
            target_length: Target length in characters
            
        Returns:
            Compressed context string
        """
        # Sort by score
        self.sort_by_score()
        
        # Build compressed context
        result_parts = []
        current_length = 0
        
        for item in self.items:
            if current_length + len(item) > target_length:
                break
            result_parts.append(item.content)
            current_length += len(item)
        
        return "\n\n".join(result_parts)
    
    def to_markdown(self) -> str:
        """Convert to markdown format"""
        lines = [
            f"# 任务上下文",
            f"**任务**: {self.task}",
            f"**关键词**: {', '.join(self.keywords)}",
            f"**来源数量**: {len(self.items)}",
            f"**总长度**: {self.total_length} 字符",
            "",
            f"## 来源详情",
            ""
        ]
        
        for i, item in enumerate(self.items, 1):
            lines.append(f"### {i}. {item.source} (评分: {item.score:.2f})")
            lines.append(item.content)
            lines.append("")
        
        return "\n".join(lines)


class EnhancedContextBuilder:
    """Enhanced context builder with intelligent selection"""
    
    def __init__(
        self,
        repo_root: Optional[Path] = None,
        max_length: int = 10000,
        enable_memory: bool = True,
        enable_git: bool = True,
        enable_vector: bool = True
    ):
        """
        Initialize context builder
        
        Args:
            repo_root: Repository root path
            max_length: Maximum context length
            enable_memory: Enable memory search
            enable_git: Enable git history
            enable_vector: Enable vector search
        """
        self.repo_root = repo_root or Path(".")
        self.max_length = max_length
        self.enable_memory = enable_memory and ENHANCED_MEMORY_AVAILABLE
        self.enable_git = enable_git and GIT_ANALYZER_AVAILABLE
        self.enable_vector = enable_vector and VECTOR_INDEX_AVAILABLE
        
        self.memory_store = None
        if self.enable_memory:
            self.memory_store = get_memory_store()
    
    def extract_keywords(self, text: str, max_keywords: int = 6) -> List[str]:
        """
        Extract keywords from text
        
        Args:
            text: Input text
            max_keywords: Maximum number of keywords
            
        Returns:
            List of keywords
        """
        if not text:
            return []
        
        # Tokenize
        tokens = text.lower().split()
        
        # Filter short tokens and duplicates
        keywords = []
        seen = set()
        
        for token in tokens:
            if len(token) < 2:
                continue
            if token in seen:
                continue
            if token in ("the", "and", "for", "are", "but", "not", "you", "all", "can", "had"):
                continue
            
            keywords.append(token)
            seen.add(token)
            
            if len(keywords) >= max_keywords:
                break
        
        return keywords
    
    def collect_memory_context(
        self,
        keywords: List[str],
        top_k: int = 5
    ) -> List[ContextItem]:
        """
        Collect context from memory
        
        Args:
            keywords: Search keywords
            top_k: Number of results to return
            
        Returns:
            List of context items
        """
        if not self.enable_memory or not self.memory_store:
            return []
        
        query = " ".join(keywords)
        results = self.memory_store.semantic_search(query, top_k=top_k * 2)
        
        items = []
        for result in results:
            # Calculate score based on relevance
            score = self._calculate_relevance_score(result.body, keywords)
            
            # Build context string
            context = f"**[{result.memory}] {result.title}**\n{result.body}"
            
            items.append(ContextItem(
                content=context,
                source=f"memory:{result.memory}",
                score=score,
                metadata={
                    "title": result.title,
                    "created_at": result.created_at,
                    "tags": result.tags
                }
            ))
        
        # Sort by score and return top_k
        items.sort(key=lambda x: x.score, reverse=True)
        return items[:top_k]
    
    def collect_git_context(
        self,
        keywords: List[str],
        top_k: int = 5
    ) -> List[ContextItem]:
        """
        Collect context from git history
        
        Args:
            keywords: Search keywords
            top_k: Number of results to return
            
        Returns:
            List of context items
        """
        if not self.enable_git:
            return []
        
        try:
            commits = read_recent_commits(self.repo_root, limit=10)
            
            items = []
            for commit in commits:
                # Calculate score based on keywords match
                score = self._calculate_relevance_score(
                    f"{commit.get('message', '')} {commit.get('files', '')}",
                    keywords
                )
                
                if score < 0.2:  # Low relevance filter
                    continue
                
                context = f"**Git Commit**\n{commit.get('message', '')}\nFiles: {', '.join(commit.get('files', []))}"
                
                items.append(ContextItem(
                    content=context,
                    source="git",
                    score=score,
                    metadata={
                        "hash": commit.get("hash"),
                        "author": commit.get("author"),
                        "date": commit.get("date")
                    }
                ))
            
            items.sort(key=lambda x: x.score, reverse=True)
            return items[:top_k]
        except Exception as e:
            print(f"Warning: Failed to collect git context: {e}")
            return []
    
    def collect_code_context(
        self,
        keywords: List[str],
        top_k: int = 5
    ) -> List[ContextItem]:
        """
        Collect context from code files
        
        Args:
            keywords: Search keywords
            top_k: Number of results to return
            
        Returns:
            List of context items
        """
        if not self.enable_vector:
            return []
        
        index_path = self.repo_root / ".vector_index"
        if not index_path.exists():
            return []
        
        try:
            query = " ".join(keywords)
            results = search_index(index_path, query, top_k=top_k * 2)
            
            items = []
            for result in results:
                score = result.get("score", 0.5)
                
                context = f"**Code**: {result['path']} (Lines {result['start_line']}-{result['end_line']})\n{result['preview']}"
                
                items.append(ContextItem(
                    content=context,
                    source="code",
                    score=score,
                    metadata={
                        "path": result["path"],
                        "start_line": result["start_line"],
                        "end_line": result["end_line"]
                    }
                ))
            
            items.sort(key=lambda x: x.score, reverse=True)
            return items[:top_k]
        except Exception as e:
            print(f"Warning: Failed to collect code context: {e}")
            return []
    
    def _calculate_relevance_score(
        self,
        text: str,
        keywords: List[str]
    ) -> float:
        """
        Calculate relevance score based on keyword matching
        
        Args:
            text: Text to score
            keywords: Keywords to match
            
        Returns:
            Score between 0.0 and 1.0
        """
        if not text or not keywords:
            return 0.0
        
        text_lower = text.lower()
        matches = 0
        total_keywords = len(keywords)
        
        for keyword in keywords:
            if keyword.lower() in text_lower:
                matches += 1
        
        # Base score from keyword matches
        base_score = matches / total_keywords if total_keywords > 0 else 0.0
        
        # Boost for multiple matches
        if matches > 1:
            base_score *= 1.2
        
        # Normalize to 0-1
        return min(base_score, 1.0)
    
    def build_context(
        self,
        task: str,
        target_length: Optional[int] = None
    ) -> EnhancedContext:
        """
        Build enhanced context for a task
        
        Args:
            task: Task description
            target_length: Target context length (defaults to max_length)
            
        Returns:
            Enhanced context object
        """
        keywords = self.extract_keywords(task)
        target_length = target_length or self.max_length
        
        context = EnhancedContext(
            task=task,
            keywords=keywords,
            max_length=target_length,
            metadata={
                "built_at": datetime.now().isoformat(),
                "sources_enabled": {
                    "memory": self.enable_memory,
                    "git": self.enable_git,
                    "vector": self.enable_vector
                }
            }
        )
        
        # Collect context from different sources
        all_items = []
        
        # Memory context (highest priority)
        if self.enable_memory:
            memory_items = self.collect_memory_context(keywords)
            all_items.extend(memory_items)
        
        # Git context
        if self.enable_git:
            git_items = self.collect_git_context(keywords)
            all_items.extend(git_items)
        
        # Code context
        if self.enable_vector:
            code_items = self.collect_code_context(keywords)
            all_items.extend(code_items)
        
        # Sort by score
        all_items.sort(key=lambda x: x.score, reverse=True)
        
        # Add items up to max_length
        for item in all_items:
            context.add_item(item)
        
        # Update metadata
        context.metadata["total_items_collected"] = len(all_items)
        context.metadata["items_added"] = len(context.items)
        
        return context


# Convenience function
def build_smart_context(
    task: str,
    repo_root: Optional[Path] = None,
    max_length: int = 10000
) -> str:
    """
    Convenience function to build smart context
    
    Args:
        task: Task description
        repo_root: Repository root path
        max_length: Maximum context length
        
    Returns:
        Context string
    """
    builder = EnhancedContextBuilder(repo_root, max_length=max_length)
    context = builder.build_context(task)
    return context.compress(max_length)


if __name__ == "__main__":
    # Demo
    task = "优化数据库查询性能，减少响应时间"
    
    print("Building enhanced context...")
    context = build_smart_context(task, max_length=5000)
    
    print("\n" + "="*60)
    print("Enhanced Context:")
    print("="*60)
    print(context)
    print("\n" + "="*60)
    print(f"Total length: {len(context)} characters")
