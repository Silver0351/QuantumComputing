import requests
from typing import List, Dict, Set
import trafilatura

def get_repo_files(repo_name: str) -> List[Dict]:
    """Get list of files from a GitHub repository"""
    print(f"\nFetching files from repository: {repo_name}")
    url = f"https://api.github.com/repos/{repo_name}/contents"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    print(f"Error fetching repository: {response.status_code}")
    return []

def get_file_content(url: str) -> str:
    """Get content of a file from its raw GitHub URL"""
    response = requests.get(url)
    if response.status_code == 200:
        return response.text
    return ""

def find_matching_docs(repo_name: str) -> List[Dict]:
    """
    Find pairs of code files and documentation files within the same repository
    """
    print("\nExamining repository...")

    # Get all files from the repository
    files = get_repo_files(repo_name)

    # Find code files and documentation files
    code_files = []
    doc_files = []

    for file in files:
        if file['name'].lower().endswith('code.txt'):
            code_files.append(file)
        elif file['name'].lower().endswith('.txt'):
            doc_files.append(file)

    print("\nCode files found:")
    for file in code_files:
        print(f"- {file['name']}")

    print(f"\nTotal code files found: {len(code_files)}")
    print(f"Potential documentation files found: {len(doc_files)}")

    # Match code files with their documentation
    matches = []
    for code_file in code_files:
        # Get the base name by removing 'code.txt'
        base_name = code_file['name'][:-8]  # Remove 'code.txt'
        doc_name = base_name + '.txt'

        # Find matching documentation file
        matching_docs = [f for f in doc_files if f['name'].lower() == doc_name.lower()]

        if matching_docs:
            code_content = get_file_content(code_file['download_url'])
            doc_content = get_file_content(matching_docs[0]['download_url'])

            matches.append({
                'code_file': code_file['name'],
                'doc_file': matching_docs[0]['name'],
                'code_content': code_content,
                'doc_content': doc_content,
                'code_url': code_file['download_url'],
                'doc_url': matching_docs[0]['download_url']
            })
            print(f"Matched: {code_file['name']} ↔ {matching_docs[0]['name']}")

    print(f"\nTotal matches found: {len(matches)}")
    return matches

def extract_implementation_details(content: str) -> Dict[str, str]:
    """Extract implementation details and system integration aspects"""
    sections = {
        'overview': [],
        'implementation': [],
        'system_integration': [],
        'quantum_classical_interface': []
    }

    current_section = 'overview'
    for line in content.split('\n'):
        line = line.strip()
        lower_line = line.lower()

        # Determine section based on content
        if 'implementation' in lower_line or 'how it works' in lower_line:
            current_section = 'implementation'
        elif 'system' in lower_line or 'integration' in lower_line:
            current_section = 'system_integration'
        elif 'quantum' in lower_line and 'classical' in lower_line:
            current_section = 'quantum_classical_interface'

        if line:
            sections[current_section].append(line)

    return {
        section: '\n'.join(lines)
        for section, lines in sections.items()
        if lines
    }

def analyze_documentation():
    """Analyze documentation files for quantum computing concepts"""
    print("Starting documentation analysis...")

    matches = find_matching_docs("Silver0351/Topological-Quantum-Architecture-Readme")

    print(f"Found {len(matches)} code-documentation pairs")

    docs_analysis = {}
    for match in matches:
        print(f"\nAnalyzing pair: {match['code_file']} - {match['doc_file']}")

        implementation_details = extract_implementation_details(match['doc_content'])

        docs_analysis[match['code_file']] = {
            'doc_file': match['doc_file'],
            'implementation': implementation_details,
            'code_content': match['code_content'],
            'doc_content': match['doc_content'],
            'code_url': match['code_url'],
            'doc_url': match['doc_url']
        }

        print("Extracted implementation details from documentation")

    return docs_analysis

# Debug test
if __name__ == "__main__":
    print("=== Quantum Documentation Analysis ===")
    docs = analyze_documentation()

    print("\nSummary of findings:")
    for code_file, info in docs.items():
        print(f"\nCode File: {code_file}")
        print(f"Documentation File: {info['doc_file']}")
        print("Implementation sections found:")
        for section, content in info['implementation'].items():
            print(f"- {section}: {len(content)} characters")