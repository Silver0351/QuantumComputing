import sqlite3
from dataclasses import dataclass
from typing import Dict, List, Optional
import json

@dataclass
class CodeSegment:
    title: str
    content: str
    language: str
    concepts: Dict[str, List[str]]
    related_doc: Optional[str]
    timestamp: str

class CodeLibrary:
    def __init__(self):
        self.conn = sqlite3.connect(':memory:')
        self.cursor = self.conn.cursor()
        self._create_tables()
        print("Initialized CodeLibrary")

    def _create_tables(self):
        """Create the necessary database tables"""
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS code_segments (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL UNIQUE,
            content TEXT NOT NULL,
            language TEXT NOT NULL,
            concepts TEXT NOT NULL,
            related_doc TEXT,
            timestamp TEXT NOT NULL
        )
        ''')
        self.conn.commit()

    def add_segment(self, segment: CodeSegment):
        """Add a code segment to the database"""
        try:
            print(f"\nAdding code segment: {segment.title}")
            print(f"Related documentation: {segment.related_doc}")

            self.cursor.execute('''
            INSERT INTO code_segments 
            (title, content, language, concepts, related_doc, timestamp)
            VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                segment.title,
                segment.content,
                segment.language,
                json.dumps(segment.concepts),
                segment.related_doc,
                segment.timestamp
            ))
            self.conn.commit()
            print(f"Successfully added code segment: {segment.title}")
        except sqlite3.IntegrityError:
            print(f"Code segment already exists: {segment.title}")

    def get_segment(self, title: str) -> Optional[CodeSegment]:
        """Retrieve a code segment by title"""
        print(f"\nLooking for code segment: {title}")
        self.cursor.execute('SELECT * FROM code_segments WHERE title = ?', (title,))
        row = self.cursor.fetchone()

        if row:
            print(f"Found code segment: {row[1]}")
            return CodeSegment(
                title=row[1],
                content=row[2],
                language=row[3],
                concepts=json.loads(row[4]),
                related_doc=row[5],
                timestamp=row[6]
            )
        print(f"No code segment found for title: {title}")

        # Try with explicit ' code.txt' suffix
        if not title.lower().endswith(' code.txt'):
            alternate_title = title[:-4] + ' code.txt' if title.lower().endswith('.txt') else title + ' code.txt'
            print(f"Trying alternate title: {alternate_title}")
            return self.get_segment(alternate_title)

        return None

    def get_all_segments(self) -> List[CodeSegment]:
        """Retrieve all code segments"""
        self.cursor.execute('SELECT * FROM code_segments')
        return [
            CodeSegment(
                title=row[1],
                content=row[2],
                language=row[3],
                concepts=json.loads(row[4]),
                related_doc=row[5],
                timestamp=row[6]
            )
            for row in self.cursor.fetchall()
        ]

    def search_by_concept(self, concept: str) -> List[CodeSegment]:
        """Search code segments by quantum computing concept"""
        self.cursor.execute(
            'SELECT * FROM code_segments WHERE concepts LIKE ?',
            (f'%{concept}%',)
        )
        return [
            CodeSegment(
                title=row[1],
                content=row[2],
                language=row[3],
                concepts=json.loads(row[4]),
                related_doc=row[5],
                timestamp=row[6]
            )
            for row in self.cursor.fetchall()
        ]

def analyze_code_content(content: str) -> Dict[str, List[str]]:
    """Analyze code content for quantum computing concepts"""
    concepts = {
        'quantum_states': [
            'qubit', 'state', 'superposition', 'measurement',
            'quantum_state', 'wave_function'
        ],
        'quantum_gates': [
            'hadamard', 'cnot', 'pauli', 'rotation',
            'quantum_gate', 'unitary'
        ],
        'topology': [
            'topology', 'braiding', 'manifold', 'geometric',
            'anyons', 'surface_code'
        ],
        'error_correction': [
            'error', 'correction', 'stabilizer', 'syndrome',
            'fault_tolerant', 'quantum_error'
        ]
    }

    found_concepts = {}
    content_lower = content.lower()

    for category, keywords in concepts.items():
        matches = [kw for kw in keywords if kw in content_lower]
        if matches:
            found_concepts[category] = matches

    return found_concepts

def detect_language(content: str) -> str:
    """Detect the programming language of a code segment"""
    language_indicators = {
        'python': ['def ', 'import ', 'class ', 'print(', '    '],
        'javascript': ['function', 'const ', 'let ', 'var ', '=>'],
        'java': ['public class', 'private', 'void', 'String[]'],
        'cpp': ['#include', 'std::', 'void', 'int main']
    }

    scores = {lang: 0 for lang in language_indicators}
    for lang, indicators in language_indicators.items():
        for indicator in indicators:
            if indicator in content:
                scores[lang] += 1

    if not any(scores.values()):
        return 'text'
    return max(scores.items(), key=lambda x: x[1])[0]