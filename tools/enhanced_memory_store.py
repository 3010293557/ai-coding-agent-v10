"""
Enhanced Memory Store with Vector Storage Support
支持向量存储的增强记忆系统
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List, Optional

try:
    import chromadb
    from chromadb.config import Settings
    CHROMADB_AVAILABLE = True
except ImportError:
    CHROMADB_AVAILABLE = False


@dataclass(frozen=True)
class MemoryEntry:
    """Memory entry base class"""
    memory: str
    title: str
    body: str
    created_at: str
    tags: List[str] = field(default_factory=list)
    metadata: Dict[str, Any] = field(default_factory=dict)
    embedding: Optional[List[float]] = None


class EnhancedMemoryStore:
    """Enhanced memory store with vector search capabilities"""
    
    def __init__(self, db_path: Optional[Path] = None):
        """
        Initialize the enhanced memory store
        
        Args:
            db_path: Path to ChromaDB database (defaults to .memory/vector_db)
        """
        self.db_path = db_path or Path(".memory/vector_db")
        self._collection = None
        self._client = None
        
        if CHROMADB_AVAILABLE:
            self._init_vector_db()
    
    def _init_vector_db(self):
        """Initialize ChromaDB client and collection"""
        try:
            self._client = chromadb.PersistentClient(
                path=str(self.db_path),
                settings=Settings(anonymized_telemetry=False)
            )
            self._collection = self._client.get_or_create_collection(
                name="memory_entries",
                metadata={"description": "AI coding memory entries"}
            )
        except Exception as e:
            print(f"Warning: Failed to initialize vector database: {e}")
            self._client = None
            self._collection = None
    
    def add_entry(
        self,
        memory: str,
        title: str,
        body: str,
        tags: Optional[List[str]] = None,
        metadata: Optional[Dict[str, Any]] = None
    ) -> str:
        """
        Add a new memory entry
        
        Args:
            memory: Memory type (bugs, patterns, decisions, etc.)
            title: Entry title
            body: Entry content
            tags: Optional tags for categorization
            metadata: Optional additional metadata
            
        Returns:
            Entry ID
        """
        created_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        
        # Create entry
        entry = MemoryEntry(
            memory=memory,
            title=title,
            body=body,
            created_at=created_at,
            tags=tags or [],
            metadata=metadata or {}
        )
        
        # Generate unique ID
        entry_id = f"{memory}_{datetime.now().timestamp()}"
        
        # Add to vector store if available
        if self._collection:
            try:
                self._collection.add(
                    ids=[entry_id],
                    documents=[body],
                    metadatas={
                        "memory": memory,
                        "title": title,
                        "created_at": created_at,
                        "tags": json.dumps(tags or []),
                        **(metadata or {})
                    }
                )
            except Exception as e:
                print(f"Warning: Failed to add to vector store: {e}")
        
        # Also append to markdown file for backward compatibility
        self._append_to_markdown(entry)
        
        return entry_id
    
    def semantic_search(
        self,
        query: str,
        memory_type: Optional[str] = None,
        top_k: int = 5
    ) -> List[MemoryEntry]:
        """
        Semantic search using vector similarity
        
        Args:
            query: Search query
            memory_type: Optional filter by memory type
            top_k: Number of results to return
            
        Returns:
            List of matching memory entries
        """
        if not self._collection:
            print("Warning: Vector store not available, falling back to keyword search")
            return self.keyword_search(query, memory_type, top_k)
        
        try:
            # Build filter
            where = None
            if memory_type:
                where = {"memory": memory_type}
            
            # Query vector store
            results = self._collection.query(
                query_texts=[query],
                n_results=top_k,
                where=where
            )
            
            # Convert results to MemoryEntry
            entries = []
            if results["documents"] and results["documents"][0]:
                for i, doc in enumerate(results["documents"][0]):
                    metadata = results["metadatas"][0][i]
                    tags = json.loads(metadata.get("tags", "[]"))
                    
                    entries.append(MemoryEntry(
                        memory=metadata["memory"],
                        title=metadata["title"],
                        created_at=metadata["created_at"],
                        body=doc,
                        tags=tags,
                        metadata={k: v for k, v in metadata.items() 
                                if k not in ["memory", "title", "created_at", "tags"]}
                    ))
            
            return entries
        except Exception as e:
            print(f"Error in semantic search: {e}")
            return []
    
    def keyword_search(
        self,
        query: str,
        memory_type: Optional[str] = None,
        top_k: int = 5
    ) -> List[MemoryEntry]:
        """
        Keyword-based search (fallback when vector store unavailable)
        
        Args:
            query: Search query
            memory_type: Optional filter by memory type
            top_k: Number of results to return
            
        Returns:
            List of matching memory entries
        """
        from .memory_store import MEMORY_FILES, search_memory
        
        results = []
        seen = set()
        
        memories_to_search = MEMORY_FILES if not memory_type else [memory_type]
        
        for mem_type in memories_to_search:
            for entry in search_memory(Path("."), mem_type, query):
                key = (mem_type, entry.created_at, entry.title)
                if key in seen:
                    continue
                seen.add(key)
                
                results.append(MemoryEntry(
                    memory=mem_type,
                    title=entry.title,
                    created_at=entry.created_at,
                    body=entry.body,
                    metadata={}
                ))
                
                if len(results) >= top_k:
                    return results
        
        return results
    
    def get_recent_entries(
        self,
        memory_type: Optional[str] = None,
        limit: int = 10
    ) -> List[MemoryEntry]:
        """
        Get recent memory entries
        
        Args:
            memory_type: Optional filter by memory type
            limit: Number of entries to return
            
        Returns:
            List of recent memory entries
        """
        if not self._collection:
            return []
        
        try:
            where = None
            if memory_type:
                where = {"memory": memory_type}
            
            results = self._collection.get(
                limit=limit,
                where=where,
                include=["documents", "metadatas"]
            )
            
            entries = []
            if results["documents"]:
                for i, doc in enumerate(results["documents"]):
                    metadata = results["metadatas"][i]
                    tags = json.loads(metadata.get("tags", "[]"))
                    
                    entries.append(MemoryEntry(
                        memory=metadata["memory"],
                        title=metadata["title"],
                        created_at=metadata["created_at"],
                        body=doc,
                        tags=tags,
                        metadata={k: v for k, v in metadata.items() 
                                if k not in ["memory", "title", "created_at", "tags"]}
                    ))
            
            # Sort by created_at (newest first)
            entries.sort(key=lambda x: x.created_at, reverse=True)
            return entries[:limit]
        except Exception as e:
            print(f"Error getting recent entries: {e}")
            return []
    
    def _append_to_markdown(self, entry: MemoryEntry):
        """Append entry to markdown file for backward compatibility"""
        memory_root = Path("memory")
        memory_file = memory_root / f"{entry.memory}.md"
        
        if not memory_file.exists():
            return
        
        try:
            with open(memory_file, "a", encoding="utf-8") as f:
                f.write("\n---\n\n")
                f.write(f"## {entry.created_at} | {entry.title}\n\n")
                f.write(f"{entry.body}\n")
                
                if entry.tags:
                    f.write(f"\n**Tags:** {', '.join(entry.tags)}\n")
                
                if entry.metadata:
                    f.write(f"\n**Metadata:** {json.dumps(entry.metadata, ensure_ascii=False)}\n")
        except Exception as e:
            print(f"Warning: Failed to append to markdown: {e}")
    
    def export_backup(self, backup_path: Optional[Path] = None) -> Path:
        """
        Export all memory entries to a backup file
        
        Args:
            backup_path: Optional backup file path
            
        Returns:
            Path to backup file
        """
        if not backup_path:
            backup_path = Path(f".memory/backup_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json")
        
        if not self._collection:
            print("Warning: Vector store not available")
            return backup_path
        
        try:
            results = self._collection.get(include=["documents", "metadatas"])
            
            backup_data = {
                "exported_at": datetime.now().isoformat(),
                "total_entries": len(results["ids"]),
                "entries": []
            }
            
            for i, entry_id in enumerate(results["ids"]):
                backup_data["entries"].append({
                    "id": entry_id,
                    "document": results["documents"][i],
                    "metadata": results["metadatas"][i]
                })
            
            with open(backup_path, "w", encoding="utf-8") as f:
                json.dump(backup_data, f, ensure_ascii=False, indent=2)
            
            return backup_path
        except Exception as e:
            print(f"Error exporting backup: {e}")
            return backup_path
    
    def restore_backup(self, backup_path: Path) -> int:
        """
        Restore memory entries from backup file
        
        Args:
            backup_path: Path to backup file
            
        Returns:
            Number of restored entries
        """
        if not backup_path.exists():
            print(f"Backup file not found: {backup_path}")
            return 0
        
        try:
            with open(backup_path, "r", encoding="utf-8") as f:
                backup_data = json.load(f)
            
            restored_count = 0
            for entry in backup_data["entries"]:
                try:
                    self._collection.add(
                        ids=[entry["id"]],
                        documents=[entry["document"]],
                        metadatas=entry["metadata"]
                    )
                    restored_count += 1
                except Exception as e:
                    print(f"Warning: Failed to restore entry {entry['id']}: {e}")
            
            return restored_count
        except Exception as e:
            print(f"Error restoring backup: {e}")
            return 0
    
    def get_statistics(self) -> Dict[str, Any]:
        """
        Get memory store statistics
        
        Returns:
            Dictionary with statistics
        """
        stats = {
            "vector_store_available": CHROMADB_AVAILABLE,
            "total_entries": 0,
            "entries_by_type": {},
            "oldest_entry": None,
            "newest_entry": None
        }
        
        if not self._collection:
            return stats
        
        try:
            results = self._collection.get(include=["metadatas"])
            
            if results["metadatas"]:
                stats["total_entries"] = len(results["metadatas"])
                
                # Count by memory type
                for metadata in results["metadatas"]:
                    mem_type = metadata.get("memory", "unknown")
                    stats["entries_by_type"][mem_type] = \
                        stats["entries_by_type"].get(mem_type, 0) + 1
                
                # Find oldest and newest
                created_dates = [
                    metadata.get("created_at", "") 
                    for metadata in results["metadatas"]
                    if metadata.get("created_at")
                ]
                
                if created_dates:
                    stats["oldest_entry"] = min(created_dates)
                    stats["newest_entry"] = max(created_dates)
        except Exception as e:
            print(f"Error getting statistics: {e}")
        
        return stats


# Global instance
_memory_store: Optional[EnhancedMemoryStore] = None


def get_memory_store() -> EnhancedMemoryStore:
    """Get or create global memory store instance"""
    global _memory_store
    if _memory_store is None:
        _memory_store = EnhancedMemoryStore()
    return _memory_store


if __name__ == "__main__":
    # Demo usage
    store = EnhancedMemoryStore()
    
    # Add some sample entries
    store.add_entry(
        memory="bugs",
        title="Test Bug",
        body="This is a test bug entry",
        tags=["test", "demo"]
    )
    
    # Search
    results = store.semantic_search("test bug", top_k=5)
    print(f"Found {len(results)} results")
    
    # Statistics
    stats = store.get_statistics()
    print(f"Statistics: {json.dumps(stats, indent=2)}")
