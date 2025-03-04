"""Repository content search and analysis utility"""
import requests
from typing import List, Dict, Set
from collections import defaultdict

def get_repo_files(repo_name: str) -> List[Dict]:
    """Get list of files from a GitHub repository"""
    print(f"\nFetching files from repository: {repo_name}")
    url = f"https://api.github.com/repos/{repo_name}/contents"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    print(f"Error fetching repository: {response.status_code}")
    return []

def compare_repositories():
    """Compare files between readme and code repositories"""
    # Get files from both repositories
    readme_files = get_repo_files("Silver0351/Topological-Quantum-Architecture-Readme")
    code_files = get_repo_files("Silver0351/Topological-Quantum-Architecture-Code-segments")

    # Extract file names
    readme_names = {f['name'] for f in readme_files if f['name'].endswith('.txt')}
    code_names = {f['name'] for f in code_files if f['name'].lower().endswith(' code.txt')}

    # Create lookup dictionaries
    readme_lookup = defaultdict(list)
    code_lookup = defaultdict(list)

    for name in readme_names:
        base = name[:-4].lower()  # Remove '.txt'
        readme_lookup[base].append(name)

    for name in code_names:
        base = name[:-9].lower()  # Remove ' code.txt'
        code_lookup[base].append(name)

    # Find matching pairs
    all_bases = set(readme_lookup.keys()) | set(code_lookup.keys())
    matched_pairs = []

    for base in sorted(all_bases):
        readmes = readme_lookup[base]
        codes = code_lookup[base]
        if readmes and codes:
            matched_pairs.append((readmes[0], codes[0]))

    return matched_pairs

if __name__ == "__main__":
    print("=== Quantum Documentation Analysis ===")
    compare_repositories()