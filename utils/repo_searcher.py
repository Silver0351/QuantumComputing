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

def find_matching_docs(repo1: str, repo2: str) -> List[Dict]:
    """Find code files and their corresponding documentation files"""
    files1 = get_repo_files(repo1)
    files2 = get_repo_files(repo2)

    matches = []
    for file1 in files1:
        if file1['name'].lower().endswith('code.txt'):
            # Remove 'code.txt' and search for corresponding doc file
            base_name = file1['name'].lower().replace('code.txt', '.txt')
            matching_docs = [f for f in files2 if f['name'].lower() == base_name]

            if matching_docs:
                code_content = get_file_content(file1['download_url'])
                doc_content = get_file_content(matching_docs[0]['download_url'])

                # Only include if content contains quantum-related terms
                if any(term in code_content.lower() + doc_content.lower() for term in [
                    'quantum', 'qubit', 'superposition', 'entanglement',
                    'topology', 'error correction', 'gate', 'circuit'
                ]):
                    matches.append({
                        'code_file': file1['name'],
                        'doc_file': matching_docs[0]['name'],
                        'code_content': code_content,
                        'doc_content': doc_content,
                        'code_url': file1['download_url'],
                        'doc_url': matching_docs[0]['download_url']
                    })

    return matches

def extract_implementation_details(content: str) -> Dict[str, str]:
    """Extract implementation details and system integration aspects"""
    sections = {
        'overview': [],
        'implementation': [],
        'system_integration': [],
        'quantum_classical_interface': []
    }

    current_section = []
    current_type = 'overview'

    for line in content.split('\n'):
        line = line.strip()
        lower_line = line.lower()

        # Determine section type based on content
        if any(kw in lower_line for kw in ['implement', 'execution', 'process']):
            current_type = 'implementation'
        elif any(kw in lower_line for kw in ['system', 'integrat', 'architectur']):
            current_type = 'system_integration'
        elif any(kw in lower_line for kw in ['classical', 'interface', 'quantum-classical']):
            current_type = 'quantum_classical_interface'

        if line:
            sections[current_type].append(line)

    return {
        section: '\n'.join(lines)
        for section, lines in sections.items()
        if lines
    }

def analyze_documentation():
    """Analyze documentation files for quantum computing concepts"""
    print("Starting documentation analysis...")

    print("\nFetching files and matching code with documentation...")
    matches = find_matching_docs(
        "Silver0351/Topological-Quantum-Architecture-Readme",
        "Silver0351/Quantum-Architecture"
    )
    print(f"Found {len(matches)} matching code-documentation pairs")

    docs_analysis = {}
    for match in matches:
        print(f"\nAnalyzing pair: {match['code_file']} - {match['doc_file']}")

        # Extract implementation details from documentation
        implementation_details = extract_implementation_details(match['doc_content'])

        docs_analysis[match['code_file']] = {
            'doc_file': match['doc_file'],
            'implementation': implementation_details,
            'code_content': match['code_content'],
            'doc_content': match['doc_content'],
            'code_url': match['code_url'],
            'doc_url': match['doc_url']
        }

        print(f"Extracted {len(implementation_details)} sections of implementation details")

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