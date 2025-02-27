import sqlite3
from typing import Dict, List, Optional
import json
import requests
from dataclasses import dataclass
from datetime import datetime
from utils.code_library import CodeLibrary, CodeSegment, analyze_code_content, detect_language

@dataclass
class DocumentEntry:
    title: str
    content: str
    categories: List[str]
    is_code: bool
    related_file: Optional[str]
    concepts: Dict[str, List[str]]
    timestamp: str

def get_base_name(filename: str) -> str:
    """Extract base name from file name, removing 'code' suffix and extension"""
    print(f"Getting base name for: {filename}")
    if filename.lower().endswith(' code.txt'):
        base_name = filename[:-9]  # Remove ' code.txt'
        print(f"Found code file, base name: {base_name}")
        return base_name
    elif filename.lower().endswith('.txt'):
        base_name = filename[:-4]  # Remove '.txt'
        print(f"Found documentation file, base name: {base_name}")
        return base_name
    return filename

def get_related_filename(base_name: str, want_code_file: bool) -> str:
    """Get the related filename based on the base name"""
    related_file = f"{base_name} code.txt" if want_code_file else f"{base_name}.txt"
    print(f"Creating related filename: {related_file} (code_file={want_code_file})")
    return related_file

class DocumentationDatabase:
    def __init__(self):
        self.conn = sqlite3.connect(':memory:')
        self.cursor = self.conn.cursor()
        self._create_tables()
        self.code_library = CodeLibrary()

    def _create_tables(self):
        """Create the necessary database tables"""
        self.cursor.execute('''
        CREATE TABLE IF NOT EXISTS documents (
            id INTEGER PRIMARY KEY,
            title TEXT NOT NULL UNIQUE,
            content TEXT NOT NULL,
            categories TEXT NOT NULL,
            is_code BOOLEAN NOT NULL,
            related_file TEXT,
            concepts TEXT NOT NULL,
            timestamp TEXT NOT NULL
        )
        ''')
        self.conn.commit()

    def add_document(self, entry: DocumentEntry):
        """Add a document to the database"""
        try:
            print(f"\nAdding document: {entry.title}")
            print(f"Is code file: {entry.is_code}")
            print(f"Related file: {entry.related_file}")

            self.cursor.execute('''
            INSERT INTO documents 
            (title, content, categories, is_code, related_file, concepts, timestamp)
            VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (
                entry.title,
                entry.content,
                json.dumps(entry.categories),
                entry.is_code,
                entry.related_file,
                json.dumps(entry.concepts),
                entry.timestamp
            ))
            self.conn.commit()
            print(f"Successfully added document: {entry.title}")
        except sqlite3.IntegrityError:
            print(f"Document already exists: {entry.title}")

    def get_all_documents(self) -> List[DocumentEntry]:
        """Retrieve all documents"""
        self.cursor.execute('SELECT * FROM documents')
        return [
            DocumentEntry(
                title=row[1],
                content=row[2],
                categories=json.loads(row[3]),
                is_code=bool(row[4]),
                related_file=row[5],
                concepts=json.loads(row[6]),
                timestamp=row[7]
            )
            for row in self.cursor.fetchall()
        ]

def populate_database() -> DocumentationDatabase:
    """Populate the database with documents from the repository"""
    db = DocumentationDatabase()

    # Get repository contents
    url = "https://api.github.com/repos/Silver0351/Topological-Quantum-Architecture-Readme/contents"
    response = requests.get(url)

    if response.status_code != 200:
        print(f"Error fetching repository: {response.status_code}")
        return db

    files = response.json()

    for file in files:
        if file['name'].endswith('.txt'):
            # Get file content
            content_response = requests.get(file['download_url'])
            if content_response.status_code == 200:
                content = content_response.text
                is_code = file['name'].lower().endswith(' code.txt')
                base_name = get_base_name(file['name'])

                # Get related filename
                related_doc = get_related_filename(base_name, not is_code)

                # Create document entry
                entry = DocumentEntry(
                    title=file['name'],
                    content=content,
                    categories=['code'] if is_code else ['documentation'],
                    is_code=is_code,
                    related_file=related_doc,
                    concepts=analyze_file_content(content),
                    timestamp=datetime.now().isoformat()
                )

                db.add_document(entry)
                print(f"Added document: {file['name']}")

                # If this is a code file, also add it to the code library
                if is_code:
                    code_segment = CodeSegment(
                        title=file['name'],
                        content=content,
                        language=detect_language(content),
                        concepts=analyze_code_content(content),
                        related_doc=related_doc,
                        timestamp=datetime.now().isoformat()
                    )
                    db.code_library.add_segment(code_segment)
                    print(f"Added code segment: {file['name']}")

    return db

def analyze_file_content(content: str) -> Dict[str, List[str]]:
    """Analyze file content for quantum computing concepts"""
    concepts = {
        'quantum_states': [
            'quantum state', 'superposition', 'qubit state', 'wave function',
            'quantum mechanics', 'quantum memory', 'state preparation'
        ],
        'quantum_gates': [
            'quantum gate', 'hadamard', 'cnot', 'pauli', 'quantum circuit',
            'unitary', 'gate operation', 'quantum operation'
        ],
        'topology': [
            'topological', 'topology', 'geometric phase', 'berry phase',
            'anyons', 'manifold', 'topological protection', 'stability'
        ],
        'error_correction': [
            'error correction', 'quantum error', 'stabilizer', 'surface code',
            'fault tolerance', 'error mitigation', 'quantum robustness'
        ],
        'system_integration': [
            'classical-quantum interface', 'hybrid computing',
            'quantum control', 'measurement', 'quantum-inspired'
        ]
    }

    found_concepts = {}
    content_lower = content.lower()

    for category, keywords in concepts.items():
        matches = [kw for kw in keywords if kw in content_lower]
        if matches:
            found_concepts[category] = matches

    return found_concepts