"""Manages immutability of directories and files using chattr for consistent indexing"""
import subprocess
import logging
from typing import List, Tuple, Optional
import os

logger = logging.getLogger(__name__)

class ImmutableManager:
    """Manages immutable flags for directories and files"""
    
    @staticmethod
    def check_immutable(path: str) -> bool:
        """Check if a file or directory is immutable"""
        try:
            # Use lsattr to check immutable status
            result = subprocess.run(['lsattr', path], 
                                 capture_output=True, 
                                 text=True)
            # Check if 'i' flag is present
            return 'i' in result.stdout
        except Exception as e:
            logger.error(f"Error checking immutable status: {str(e)}")
            return False

    @staticmethod
    def set_immutable(path: str) -> bool:
        """Set immutable flag on file or directory"""
        try:
            subprocess.run(['chattr', '+i', path], check=True)
            logger.info(f"Set immutable flag on: {path}")
            return True
        except Exception as e:
            logger.error(f"Error setting immutable flag: {str(e)}")
            return False

    @staticmethod
    def remove_immutable(path: str) -> bool:
        """Remove immutable flag from file or directory"""
        try:
            subprocess.run(['chattr', '-i', path], check=True)
            logger.info(f"Removed immutable flag from: {path}")
            return True
        except Exception as e:
            logger.error(f"Error removing immutable flag: {str(e)}")
            return False

    @staticmethod
    def check_directory_tree(root_path: str) -> List[Tuple[str, bool]]:
        """Check immutable status of all files in directory tree"""
        results = []
        try:
            for root, dirs, files in os.walk(root_path):
                # Check directories
                for d in dirs:
                    path = os.path.join(root, d)
                    is_immutable = ImmutableManager.check_immutable(path)
                    results.append((path, is_immutable))
                
                # Check files
                for f in files:
                    path = os.path.join(root, f)
                    is_immutable = ImmutableManager.check_immutable(path)
                    results.append((path, is_immutable))
                    
            return results
        except Exception as e:
            logger.error(f"Error checking directory tree: {str(e)}")
            return []

    @staticmethod
    def prepare_for_update(paths: List[str]) -> bool:
        """Prepare paths for update by removing immutable flags if present"""
        try:
            immutable_paths = []
            
            # Check which paths are immutable
            for path in paths:
                if ImmutableManager.check_immutable(path):
                    immutable_paths.append(path)
            
            if not immutable_paths:
                return True
                
            # Log warning about immutable paths
            logger.warning(f"Found {len(immutable_paths)} immutable paths that need updating")
            for path in immutable_paths:
                logger.warning(f"Immutable path: {path}")
                
            # Remove immutable flags
            for path in immutable_paths:
                if not ImmutableManager.remove_immutable(path):
                    return False
                    
            return True
            
        except Exception as e:
            logger.error(f"Error preparing paths for update: {str(e)}")
            return False

    @staticmethod
    def restore_immutable(paths: List[str]) -> bool:
        """Restore immutable flags after update"""
        try:
            for path in paths:
                if not ImmutableManager.set_immutable(path):
                    return False
            return True
        except Exception as e:
            logger.error(f"Error restoring immutable flags: {str(e)}")
            return False
