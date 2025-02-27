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

def normalize_filename(filename: str) -> str:
    """Normalize filename for comparison"""
    return filename.lower().strip().replace(' ', '')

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

def find_matching_file(filename: str, all_files: List[Dict]) -> Optional[Dict]:
    """Find matching file using fuzzy matching"""
    normalized_name = normalize_filename(filename)
    for file in all_files:
        if normalize_filename(file['name']) == normalized_name:
            return file
    return None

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
    """Populate the database with documents from both repositories"""
    db = DocumentationDatabase()

    # Get repository contents from both repositories
    readme_url = "https://api.github.com/repos/Silver0351/Topological-Quantum-Architecture-Readme/contents"
    code_url = "https://api.github.com/repos/Silver0351/Topological-Quantum-Architecture-Code-segments/contents"

    readme_response = requests.get(readme_url)
    code_response = requests.get(code_url)

    if readme_response.status_code != 200 or code_response.status_code != 200:
        print(f"Error fetching repositories: Readme {readme_response.status_code}, Code {code_response.status_code}")
        return db

    readme_files = readme_response.json()
    code_files = code_response.json()

    # Process readme files first
    for file in readme_files:
        if file['name'].endswith('.txt') and not file['name'].lower().endswith(' code.txt'):
            content_response = requests.get(file['download_url'])
            if content_response.status_code == 200:
                content = content_response.text
                base_name = get_base_name(file['name'])

                # Look for matching code file
                expected_code_name = f"{base_name} code.txt"
                matching_code = find_matching_file(expected_code_name, code_files)

                if matching_code:
                    print(f"Found matching code file: {matching_code['name']} for {file['name']}")
                    related_doc = matching_code['name']
                else:
                    print(f"No matching code file found for: {file['name']}")
                    related_doc = f"{base_name} code.txt"  # Store expected name anyway

                # Create document entry
                entry = DocumentEntry(
                    title=file['name'],
                    content=content,
                    categories=['documentation'],
                    is_code=False,
                    related_file=related_doc,
                    concepts=analyze_file_content(content),
                    timestamp=datetime.now().isoformat()
                )

                db.add_document(entry)

    # Process code files
    for file in code_files:
        if file['name'].lower().endswith(' code.txt'):
            content_response = requests.get(file['download_url'])
            if content_response.status_code == 200:
                content = content_response.text
                base_name = get_base_name(file['name'])

                # Look for matching readme file
                expected_readme_name = f"{base_name}.txt"
                matching_readme = find_matching_file(expected_readme_name, readme_files)

                if matching_readme:
                    print(f"Found matching readme file: {matching_readme['name']} for {file['name']}")
                    related_doc = matching_readme['name']
                else:
                    print(f"No matching readme file found for: {file['name']}")
                    related_doc = f"{base_name}.txt"  # Store expected name anyway

                # Create document entry
                entry = DocumentEntry(
                    title=file['name'],
                    content=content,
                    categories=['code'],
                    is_code=True,
                    related_file=related_doc,
                    concepts=analyze_file_content(content),
                    timestamp=datetime.now().isoformat()
                )

                db.add_document(entry)

                # Add to code library
                code_segment = CodeSegment(
                    title=file['name'],
                    content=content,
                    language=detect_language(content),
                    concepts=analyze_code_content(content),
                    related_doc=related_doc,
                    timestamp=datetime.now().isoformat()
                )
                db.code_library.add_segment(code_segment)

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