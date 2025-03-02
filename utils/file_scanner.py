"""
OPSWAT File Security Scanner
"""
import hashlib
import requests
import time
from typing import Dict, Optional

class SecurityScanner:
    def __init__(self):
        self.api_url = "https://api.metadefender.com/v4"
        self.headers = {
            "apikey": None,  # Will be set via environment variable
            "Content-Type": "application/octet-stream"
        }
        
    def calculate_hash(self, data: bytes) -> str:
        """Calculate SHA256 hash of file data"""
        return hashlib.sha256(data).hexdigest()
        
    def lookup_hash(self, file_hash: str) -> Dict:
        """Look up existing scan results for file hash"""
        response = requests.get(
            f"{self.api_url}/hash/{file_hash}",
            headers=self.headers
        )
        return response.json()
        
    def scan_file(self, file_data: bytes) -> Dict:
        """Submit file for scanning"""
        response = requests.post(
            f"{self.api_url}/file",
            headers=self.headers,
            data=file_data
        )
        return response.json()
        
    def get_scan_results(self, data_id: str) -> Dict:
        """Get scan results using data ID"""
        response = requests.get(
            f"{self.api_url}/file/{data_id}",
            headers=self.headers
        )
        return response.json()
        
    def wait_for_results(self, data_id: str, timeout: int = 60) -> Optional[Dict]:
        """Wait for scan results with timeout"""
        start_time = time.time()
        while time.time() - start_time < timeout:
            results = self.get_scan_results(data_id)
            if results.get("scan_results", {}).get("scan_all_result_a") == "Clear":
                return results
            time.sleep(2)
        return None

    def verify_file(self, file_data: bytes) -> Dict:
        """Complete file verification process"""
        file_hash = self.calculate_hash(file_data)
        
        # Check if file was previously scanned
        try:
            existing_results = self.lookup_hash(file_hash)
            if existing_results.get("scan_results"):
                return existing_results
        except:
            pass
            
        # Submit for new scan
        scan_response = self.scan_file(file_data)
        data_id = scan_response.get("data_id")
        if not data_id:
            return {"error": "Failed to initiate scan"}
            
        # Wait for results
        results = self.wait_for_results(data_id)
        if not results:
            return {"error": "Scan timeout"}
            
        return results
