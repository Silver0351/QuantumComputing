import sqlite3
from typing import Dict, List, Optional
from dataclasses import dataclass
from datetime import datetime
import json
from utils.documentation_database import analyze_file_content
import trafilatura
import requests

@dataclass
class SearchHistoryEntry:
    """Represents a search history entry with concept mapping"""
    url: str
    title: str
    timestamp: str
    content_summary: str
    concepts: Dict[str, List[str]]
    category_tags: List[str]
    temporal_index: int

class SearchHistoryIndexer:
    """Manages and indexes search history with concept mapping"""
    def __init__(self):
        self.conn = sqlite3.connect(':memory:')
        self.cursor = self.conn.cursor()
        self._create_tables()

    def _create_tables(self):
        """Create necessary database tables"""
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS search_history (
            id INTEGER PRIMARY KEY,
            url TEXT NOT NULL UNIQUE,
            title TEXT NOT NULL,
            timestamp TEXT NOT NULL,
            content_summary TEXT NOT NULL,
            concepts TEXT NOT NULL,
            category_tags TEXT NOT NULL,
            temporal_index INTEGER NOT NULL
        )
        ''')
        self.conn.commit()

    async def index_url(self, url: str) -> Optional[SearchHistoryEntry]:
        """Index a URL and analyze its content for quantum concepts"""
        try:
            # Fetch content using trafilatura for better text extraction
            downloaded = trafilatura.fetch_url(url)
            content = trafilatura.extract(downloaded)
            
            if not content:
                return None

            # Extract title
            title = trafilatura.extract_title(downloaded)

            # Analyze content for quantum computing concepts
            concepts = analyze_file_content(content)

            # Generate category tags based on content
            category_tags = self._generate_category_tags(content, concepts)

            # Create entry
            entry = SearchHistoryEntry(
                url=url,
                title=title or "Untitled",
                timestamp=datetime.now().isoformat(),
                content_summary=content[:500],  # Store first 500 chars as summary
                concepts=concepts,
                category_tags=category_tags,
                temporal_index=self._get_next_temporal_index()
            )

            # Store in database
            self._store_entry(entry)

            return entry

        except Exception as e:
            print(f"Error indexing URL {url}: {str(e)}")
            return None

    def _store_entry(self, entry: SearchHistoryEntry):
        """Store a search history entry in the database"""
        self.cursor.execute('''
        INSERT INTO search_history 
        (url, title, timestamp, content_summary, concepts, category_tags, temporal_index)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            entry.url,
            entry.title,
            entry.timestamp,
            entry.content_summary,
            json.dumps(entry.concepts),
            json.dumps(entry.category_tags),
            entry.temporal_index
        ))
        self.conn.commit()

    def _get_next_temporal_index(self) -> int:
        """Get next temporal index value"""
        self.cursor.execute('SELECT MAX(temporal_index) FROM search_history')
        result = self.cursor.fetchone()[0]
        return (result or 0) + 1

    def _generate_category_tags(self, content: str, concepts: Dict[str, List[str]]) -> List[str]:
        """Generate category tags based on content and concepts"""
        tags = set()
        
        # Add concept-based tags
        for category, terms in concepts.items():
            tags.add(category)
            tags.update(terms)

        # Add additional tags based on content analysis
        if "quantum" in content.lower():
            tags.add("quantum_computing")
        if "algorithm" in content.lower():
            tags.add("algorithms")
        if "error" in content.lower():
            tags.add("error_correction")

        return list(tags)

    def get_entries_by_concept(self, concept: str) -> List[SearchHistoryEntry]:
        """Retrieve entries related to a specific concept"""
        self.cursor.execute('''
        SELECT * FROM search_history 
        WHERE concepts LIKE ?
        ''', (f'%{concept}%',))
        
        return [self._row_to_entry(row) for row in self.cursor.fetchall()]

    def get_entries_by_temporal_range(self, start_index: int, end_index: int) -> List[SearchHistoryEntry]:
        """Retrieve entries within a temporal index range"""
        self.cursor.execute('''
        SELECT * FROM search_history 
        WHERE temporal_index BETWEEN ? AND ?
        ORDER BY temporal_index
        ''', (start_index, end_index))
        
        return [self._row_to_entry(row) for row in self.cursor.fetchall()]

    def _row_to_entry(self, row) -> SearchHistoryEntry:
        """Convert database row to SearchHistoryEntry"""
        return SearchHistoryEntry(
            url=row[1],
            title=row[2],
            timestamp=row[3],
            content_summary=row[4],
            concepts=json.loads(row[5]),
            category_tags=json.loads(row[6]),
            temporal_index=row[7]
        )

# Global indexer instance
search_history_indexer = SearchHistoryIndexer()
