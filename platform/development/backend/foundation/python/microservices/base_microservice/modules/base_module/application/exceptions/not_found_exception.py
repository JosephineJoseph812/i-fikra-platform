class NotFoundException(Exception):
    """Exception thrown when a requested entity is not found"""
    
    def __init__(self, name: str = None, key: any = None):
        if name and key:
            super().__init__(f"Entity '{name}' ({key}) was not found.")
        else:
            super().__init__("Entity was not found.")
        
        self.entity_name = name
        self.entity_key = key