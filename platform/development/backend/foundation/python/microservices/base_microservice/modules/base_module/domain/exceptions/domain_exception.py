class DomainException(Exception):
    """Base exception for domain-level errors"""
    
    def __init__(self, message: str = None):
        super().__init__(message)
        self.message = message