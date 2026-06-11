from typing import Any, Iterable
from abc import ABC, abstractmethod


class ValueObjectBase(ABC):
    """
    Base class for value objects (immutable)
    Value objects are compared by value equality
    """
    
    @abstractmethod
    def get_equality_components(self) -> Iterable[Any]:
        """
        Returns components that define equality for this value object
        Must be implemented by derived classes
        """
        pass
    
    def __eq__(self, other: Any) -> bool:
        if other is None or type(other) != type(self):
            return False
        
        return all(
            a == b
            for a, b in zip(
                self.get_equality_components(),
                other.get_equality_components()
            )
        )
    
    def __hash__(self) -> int:
        components = list(self.get_equality_components())
        hash_code = 0
        
        for component in components:
            if component is not None:
                hash_code ^= hash(component)
        
        return hash_code
    
    def __ne__(self, other: Any) -> bool:
        return not self.__eq__(other)
    
    def get_copy(self) -> 'ValueObjectBase':
        """Create a shallow copy of the value object"""
        import copy
        return copy.copy(self)


# Example Usage:
# class Address(ValueObjectBase):
#     def __init__(self, street: str, city: str, postal_code: str):
#         self.street = street
#         self.city = city
#         self.postal_code = postal_code
#     
#     def get_equality_components(self) -> Iterable[Any]:
#         yield self.street
#         yield self.city
#         yield self.postal_code