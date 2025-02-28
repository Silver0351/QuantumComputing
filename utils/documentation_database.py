import sqlite3
from typing import Dict, List, Optional
from dataclasses import dataclass
from datetime import datetime
import json
import requests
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
    conversation_url: Optional[str] = None  # Added field for conversation links

def normalize_filename(filename: str) -> str:
    """Normalize filename for comparison"""
    return (filename.lower()
            .strip()
            .replace('-', ' ')
            .replace('_', ' ')
            .replace('.txt', ''))

def get_base_name(filename: str) -> str:
    """Extract base name from file name, removing 'code' suffix and extension"""
    print(f"Getting base name for: {filename}")
    filename_lower = filename.lower()

    if filename_lower.endswith(' code code.txt'):
        base_name = filename[:-14]  # Remove ' code code.txt'
    elif filename_lower.endswith(' code.txt'):
        base_name = filename[:-9]  # Remove ' code.txt'
    elif filename_lower.endswith('.txt'):
        base_name = filename[:-4]  # Remove '.txt'
    else:
        base_name = filename

    print(f"Base name: {base_name}")
    return base_name

def find_matching_file(base_name: str, code_files: List[Dict], is_looking_for_code: bool = True) -> Optional[Dict]:
    """Find matching file using fuzzy matching"""
    normalized_base = normalize_filename(base_name)
    print(f"Looking for matching {'code' if is_looking_for_code else 'readme'} file for: {base_name}")
    print(f"Normalized base name: {normalized_base}")

    # Special handling for known problematic pairs
    special_cases = {
        'fractalencoding': ('Fractal encoding.txt', 'Frarctal encoding code.txt'),
        'holographicameoba': ('Holographic ameoba.txt', 'Holographic ameoba code.txt')
    }

    # Check if this is a special case
    if normalized_base.replace(' ', '') in special_cases:
        readme_name, code_name = special_cases[normalized_base.replace(' ', '')]
        print(f"Special case: readme='{readme_name}', code='{code_name}'")
        expected_name = code_name if is_looking_for_code else readme_name
        print(f"Looking for: {expected_name}")

        for file in code_files:
            normalized_file = normalize_filename(file['name'])
            normalized_expected = normalize_filename(expected_name)
            print(f"Comparing: {normalized_file} with {normalized_expected}")
            if normalized_file == normalized_expected:
                print(f"Found special case match: {file['name']}")
                return file

    # Try multiple variations for regular cases
    variations = [
        f"{base_name} code.txt" if is_looking_for_code else f"{base_name}.txt",
        f"{base_name.lower()} code.txt" if is_looking_for_code else f"{base_name.lower()}.txt",
        f"{base_name.upper()} code.txt" if is_looking_for_code else f"{base_name.upper()}.txt",
        f"{base_name.title()} code.txt" if is_looking_for_code else f"{base_name.title()}.txt"
    ]

    for variation in variations:
        print(f"Trying variation: {variation}")
        normalized_variation = normalize_filename(variation)
        for file in code_files:
            normalized_file = normalize_filename(file['name'])
            if normalized_file == normalized_variation:
                print(f"Found match: {file['name']}")
                return file
            elif normalized_file.replace(' code', '') == normalized_base:
                print(f"Found match using base comparison: {file['name']}")
                return file

    print(f"No match found for {base_name}")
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
            timestamp TEXT NOT NULL,
            conversation_url TEXT  -- Added field for conversation links
        )
        ''')
        self.conn.commit()

    def add_document(self, entry: DocumentEntry):
        """Add a document to the database"""
        try:
            print(f"\nAdding document: {entry.title}")
            print(f"Is code file: {entry.is_code}")
            print(f"Related file: {entry.related_file}")
            print(f"Conversation URL: {entry.conversation_url}")

            self.cursor.execute('''
            INSERT INTO documents 
            (title, content, categories, is_code, related_file, concepts, timestamp, conversation_url)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            ''', (
                entry.title,
                entry.content,
                json.dumps(entry.categories),
                entry.is_code,
                entry.related_file,
                json.dumps(entry.concepts),
                entry.timestamp,
                entry.conversation_url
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
                timestamp=row[7],
                conversation_url=row[8]
            )
            for row in self.cursor.fetchall()
        ]

def populate_database() -> DocumentationDatabase:
    """Populate the database with documents and their conversation links"""
    db = DocumentationDatabase()
    processed_pairs = set()  # Track processed pairs to avoid duplicates

    # Get repository contents from both repositories
    readme_url = "https://api.github.com/repos/Silver0351/Topological-Quantum-Architecture-Readme/contents"
    code_url = "https://api.github.com/repos/Silver0351/Topological-Quantum-Architecture-Code-segments/contents"

    readme_response = requests.get(readme_url)
    code_response = requests.get(code_url)

    # Generate base URL for conversations
    base_conversation_url = "https://github.com/Silver0351/Topological-Quantum-Architecture-Readme/discussions"


    if readme_response.status_code != 200 or code_response.status_code != 200:
        print(f"Error fetching repositories: Readme {readme_response.status_code}, Code {code_response.status_code}")
        # Add sample quantum concepts with conversation links if repository fetch fails
        sample_concepts = {
            "Quantum States": {
                "content": """
                # Quantum States
                ## Description
                Fundamental quantum mechanical states and their properties in quantum computing.

                ## Mathematical Framework
                The quantum state can be represented as:
                $|\\psi\\rangle = \\alpha|0\\rangle + \\beta|1\\rangle$
                where $|\\alpha|^2 + |\\beta|^2 = 1$

                ## Implementation
                ```python
                class QuantumState:
                    def __init__(self, alpha, beta):
                        self.alpha = alpha
                        self.beta = beta

                    def normalize(self):
                        norm = np.sqrt(abs(self.alpha)**2 + abs(self.beta)**2)
                        self.alpha /= norm
                        self.beta /= norm
                ```

                ## Examples
                ```python
                # Create a superposition state
                state = QuantumState(1/np.sqrt(2), 1/np.sqrt(2))
                state.normalize()
                ```
                """,
                "discussion_id": "1"  # Example discussion ID
            },
            "Quantum Gates": {
                "content": """
                # Quantum Gates
                ## Description
                Basic quantum operations that manipulate quantum states.

                ## Mathematical Framework
                Hadamard gate matrix:
                $H = \\frac{1}{\\sqrt{2}}\\begin{pmatrix} 1 & 1 \\\\ 1 & -1 \\end{pmatrix}$

                ## Implementation
                ```python
                def hadamard_gate(state):
                    H = np.array([[1, 1], [1, -1]]) / np.sqrt(2)
                    return H @ state
                ```

                ## Examples
                ```python
                # Apply Hadamard to |0⟩ state
                zero_state = np.array([1, 0])
                superposition = hadamard_gate(zero_state)
                ```
                """,
                "discussion_id": "2"  # Example discussion ID
            }
        }

        # Add sample concepts to database
        for title, data in sample_concepts.items():
            doc_entry = DocumentEntry(
                title=f"{title} Documentation",
                content=data["content"],
                categories=['documentation'],
                is_code=False,
                related_file=None,
                concepts={
                    'quantum_states': ['qubit', 'superposition'],
                    'quantum_gates': ['hadamard', 'unitary']
                },
                timestamp=datetime.now().isoformat(),
                conversation_url=f"{base_conversation_url}/{data['discussion_id']}"  # Add conversation URL
            )
            db.add_document(doc_entry)
        return db

    readme_files = readme_response.json()
    code_files = code_response.json()

    # Print all files for debugging
    print("\nFound README files:")
    readme_file_names = [f['name'] for f in readme_files if f['name'].endswith('.txt') and not f['name'].lower().endswith(' code.txt')]
    for name in sorted(readme_file_names):
        print(f"- {name}")

    print("\nFound CODE files:")
    code_file_names = [f['name'] for f in code_files if f['name'].lower().endswith(' code.txt')]
    for name in sorted(code_file_names):
        print(f"- {name}")

    # Process readme files and find their code counterparts
    total_pairs = 0
    for readme_file in readme_files:
        if readme_file['name'].endswith('.txt') and not readme_file['name'].lower().endswith(' code.txt'):
            base_name = get_base_name(readme_file['name'])
            pair_key = normalize_filename(base_name)

            if pair_key in processed_pairs:
                print(f"Skipping already processed pair: {base_name}")
                continue

            # Get readme content
            readme_content_response = requests.get(readme_file['download_url'])
            if readme_content_response.status_code != 200:
                print(f"Failed to get readme content: {readme_file['name']}")
                continue

            readme_content = readme_content_response.text

            # Find matching code file using the new function
            matching_code = find_matching_file(base_name, code_files)
            matched_name = matching_code['name'] if matching_code else None

            if matching_code:
                # Get code content
                code_content_response = requests.get(matching_code['download_url'])
                if code_content_response.status_code != 200:
                    print(f"Failed to get code content: {matching_code['name']}")
                    continue

                code_content = code_content_response.text
                total_pairs += 1

                print(f"\nProcessing pair {total_pairs}:")
                print(f"README: {readme_file['name']}")
                print(f"CODE: {matching_code['name']} (matched with {matched_name})")

                # Add readme entry
                readme_entry = DocumentEntry(
                    title=readme_file['name'],
                    content=readme_content,
                    categories=['documentation'],
                    is_code=False,
                    related_file=matching_code['name'],
                    concepts=analyze_file_content(readme_content),
                    timestamp=datetime.now().isoformat(),
                    conversation_url = f"{base_conversation_url}/{total_pairs}"
                )
                db.add_document(readme_entry)

                # Add code entry
                code_entry = DocumentEntry(
                    title=matching_code['name'],
                    content=code_content,
                    categories=['code'],
                    is_code=True,
                    related_file=readme_file['name'],
                    concepts=analyze_file_content(code_content),
                    timestamp=datetime.now().isoformat(),
                    conversation_url = f"{base_conversation_url}/{total_pairs}"
                )
                db.add_document(code_entry)

                # Add to code library
                code_segment = CodeSegment(
                    title=matching_code['name'],
                    content=code_content,
                    language=detect_language(code_content),
                    concepts=analyze_code_content(code_content),
                    related_doc=readme_file['name'],
                    timestamp=datetime.now().isoformat()
                )
                db.code_library.add_segment(code_segment)

                processed_pairs.add(pair_key)
            else:
                print(f"\nWARNING: No matching code file found for: {readme_file['name']}")
                print(f"Available code files (normalized):")
                for cf in code_files:
                    if cf['name'].lower().endswith(' code.txt'):
                        print(f"- {normalize_filename(cf['name'])}")

    print(f"\nTotal pairs processed: {total_pairs}")
    print(f"Processed pairs: {len(processed_pairs)}")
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