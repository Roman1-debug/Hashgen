"""
Core hash generation functionality for hashgen.
Supports MD5, SHA1, SHA256, SHA512.
"""

import hashlib
import os
from typing import Dict, Any


class HashEngine:
    """Multi-algorithm hash generator."""
    
    def __init__(self):
        self.supported_algorithms = {
            'md5': hashlib.md5,
            'sha1': hashlib.sha1,
            'sha256': hashlib.sha256,
            'sha512': hashlib.sha512,
        }
    
    def hash_text(self, text: str, algorithm: str = 'sha256') -> Dict[str, Any]:
        """
        Generate hash of text string.
        
        Args:
            text: Text to hash
            algorithm: Hash algorithm (md5, sha1, sha256, sha512)
        
        Returns:
            Dictionary with hash result
        """
        alg = algorithm.lower()
        if alg not in self.supported_algorithms:
            return {
                'success': False,
                'error': f"Unsupported algorithm: {algorithm}. "
                         f"Supported: {', '.join(self.supported_algorithms.keys())}"
            }
        try:
            h = self.supported_algorithms[alg]()
            h.update(text.encode('utf-8'))
            return {
                'success': True,
                'algorithm': alg,
                'hash_value': h.hexdigest(),
                'input_length': len(text)
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def hash_file(self, file_path: str, algorithm: str = 'sha256') -> Dict[str, Any]:
        """
        Generate hash of file.
        
        Args:
            file_path: Path to file
            algorithm: Hash algorithm (md5, sha1, sha256, sha512)
        
        Returns:
            Dictionary with hash result
        """
        alg = algorithm.lower()
        if alg not in self.supported_algorithms:
            return {
                'success': False,
                'error': f"Unsupported algorithm: {algorithm}. "
                         f"Supported: {', '.join(self.supported_algorithms.keys())}"
            }
        if not os.path.exists(file_path):
            return {'success': False, 'error': f"File not found: {file_path}"}
        
        try:
            h = self.supported_algorithms[alg]()
            with open(file_path, 'rb') as f:
                for chunk in iter(lambda: f.read(1024 * 1024), b''):  # 1MB chunks
                    h.update(chunk)
            return {
                'success': True,
                'algorithm': alg,
                'hash_value': h.hexdigest(),
                'file_path': file_path,
                'file_size': os.path.getsize(file_path)
            }
        except Exception as e:
            return {'success': False, 'error': str(e)}
    
    def hash_multiple_algorithms(self, text: str = None, file_path: str = None) -> Dict[str, Any]:
        """
        Generate hashes using all supported algorithms.
        
        Args:
            text: Text to hash (mutually exclusive with file_path)
            file_path: File to hash (mutually exclusive with text)
        
        Returns:
            Dictionary with all hash results
        """
        if (text is None) == (file_path is None):
            return {'success': False, 'error': "Provide exactly one of text or file_path"}
        
        try:
            results = {}
            for alg, ctor in self.supported_algorithms.items():
                if text is not None:
                    h = ctor()
                    h.update(text.encode('utf-8'))
                    results[alg] = {
                        'hash_value': h.hexdigest(),
                        'input_type': 'text',
                        'input_length': len(text)
                    }
                else:
                    if not os.path.exists(file_path):
                        return {'success': False, 'error': f"File not found: {file_path}"}
                    h = ctor()
                    with open(file_path, 'rb') as f:
                        for chunk in iter(lambda: f.read(1024 * 1024), b''):
                            h.update(chunk)
                    results[alg] = {
                        'hash_value': h.hexdigest(),
                        'input_type': 'file',
                        'file_path': file_path,
                        'file_size': os.path.getsize(file_path)
                    }
            return {'success': True, 'results': results}
        except Exception as e:
            return {'success': False, 'error': str(e)}
