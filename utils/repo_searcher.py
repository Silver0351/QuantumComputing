import requests
from typing import List, Dict, Set
import trafilatura

def get_repo_files(repo_name: str) -> List[Dict]:
    """Get list of files from a GitHub repository"""
    url = f"https://api.github.com/repos/{repo_name}/contents"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    return []

def get_file_content(url: str) -> str:
    """Get content of a file from its raw GitHub URL"""
    response = requests.get(url)
    if response.status_code == 200:
        return response.text
    return ""

def find_duplicate_files(repo1: str, repo2: str) -> List[Dict]:
    """Find files that exist in both repositories with similar content"""
    files1 = get_repo_files(repo1)
    files2 = get_repo_files(repo2)

    duplicates = []
    for file1 in files1:
        file1_name = file1['name'].lower()
        # Find matching file in repo2
        matching_files = [f for f in files2 if f['name'].lower() == file1_name]

        if matching_files:
            content1 = get_file_content(file1['download_url'])
            content2 = get_file_content(matching_files[0]['download_url'])

            # Add file if it contains quantum computing related terms
            if any(term in content1.lower() for term in [
                'quantum', 'qubit', 'superposition', 'entanglement',
                'topology', 'error correction', 'gate', 'circuit'
            ]):
                duplicates.append({
                    'name': file1['name'],
                    'content': content1,
                    'url': file1['download_url']
                })

    return duplicates

def search_quantum_concepts(content: str) -> Dict[str, List[str]]:
    """Search for quantum computing concepts and their implementation details"""
    concepts = {
        'quantum_states': [
            'quantum state', 'superposition', 'qubit state', 'wave function',
            'state representation', 'quantum memory', 'state preparation',
            'quantum-classical interface'
        ],
        'quantum_gates': [
            'quantum gate', 'hadamard', 'cnot', 'pauli', 'quantum circuit',
            'gate implementation', 'quantum operations', 'classical control',
            'gate sequence'
        ],
        'topology': [
            'topological', 'topology', 'geometric phase', 'berry phase',
            'anyons', 'manifold', 'topological protection', 'stability',
            'quantum geometry'
        ],
        'error_correction': [
            'error correction', 'quantum error', 'stabilizer', 'surface code',
            'fault tolerance', 'error mitigation', 'noise reduction',
            'quantum robustness'
        ],
        'system_integration': [
            'classical-quantum interface', 'hybrid computing',
            'quantum control system', 'measurement feedback',
            'quantum-inspired algorithm'
        ]
    }

    matches = {}
    content_lower = content.lower()

    for concept, keywords in concepts.items():
        found_terms = [term for term in keywords if term in content_lower]
        if found_terms:
            matches[concept] = found_terms

    return matches

def analyze_documentation():
    """Analyze documentation files for quantum computing concepts"""
    print("Starting documentation analysis...")

    print("\nFetching files from both repositories...")
    duplicates = find_duplicate_files(
        "Silver0351/Topological-Quantum-Architecture-Readme",
        "Silver0351/Quantum-Architecture"
    )
    print(f"Found {len(duplicates)} duplicate files")

    concept_docs = {}
    for doc in duplicates:
        print(f"\nAnalyzing file: {doc['name']}")
        concepts = search_quantum_concepts(doc['content'])
        if concepts:
            # Extract implementation details and system integration aspects
            content_sections = doc['content'].split('\n\n')
            relevant_sections = []
            for section in content_sections:
                if any(keyword in section.lower() for keyword in [
                    'implementation', 'system', 'architecture',
                    'integration', 'interface', 'classical',
                    'practical', 'application'
                ]):
                    relevant_sections.append(section)

            concept_docs[doc['name']] = {
                'concepts': concepts,
                'content': doc['content'],
                'implementation_details': '\n\n'.join(relevant_sections),
                'url': doc['url']
            }
            print("Found concepts:")
            for concept, terms in concepts.items():
                print(f"  - {concept}: {', '.join(terms)}")

    return concept_docs

# Debug test
if __name__ == "__main__":
    print("=== Quantum Documentation Analysis ===")
    docs = analyze_documentation()

    print("\nSummary of findings:")
    for filename, info in docs.items():
        print(f"\nFile: {filename}")
        print("Concepts found:")
        for concept, terms in info['concepts'].items():
            print(f"- {concept}: {', '.join(terms)}")