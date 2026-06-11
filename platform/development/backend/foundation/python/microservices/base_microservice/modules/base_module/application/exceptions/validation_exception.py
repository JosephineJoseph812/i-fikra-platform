from typing import Dict, List


class ValidationException(Exception):
    """Exception thrown when validation fails"""
    
    def __init__(self, errors: Dict[str, List[str]] = None):
        super().__init__("One or more validation failures have occurred.")
        self.errors = errors or {}