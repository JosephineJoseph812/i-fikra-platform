from typing import TypeVar, Type, Callable, Optional, List
from abc import ABC


T = TypeVar('T', bound='EnumBase')


class EnumBase(ABC):
    """
    Smart enum pattern - type-safe enumeration with behavior
    """
    
    def __init__(self, id: int, name: str):
        self._id = id
        self._name = name
    
    @property
    def id(self) -> int:
        """Enum ID"""
        return self._id
    
    @property
    def name(self) -> str:
        """Enum name"""
        return self._name
    
    def __str__(self) -> str:
        return self._name
    
    def __repr__(self) -> str:
        return f"{self.__class__.__name__}(id={self._id}, name='{self._name}')"
    
    @classmethod
    def get_all(cls: Type[T]) -> List[T]:
        """Get all enumeration values"""
        return [
            getattr(cls, attr)
            for attr in dir(cls)
            if not attr.startswith('_') and isinstance(getattr(cls, attr), cls)
        ]
    
    def __eq__(self, other) -> bool:
        if not isinstance(other, EnumBase):
            return False
        
        return type(self) == type(other) and self._id == other._id
    
    def __hash__(self) -> int:
        return hash(self._id)
    
    @classmethod
    def from_value(cls: Type[T], value: int) -> T:
        """Get enumeration by ID"""
        return cls._parse(value, "value", lambda item: item.id == value)
    
    @classmethod
    def from_display_name(cls: Type[T], display_name: str) -> T:
        """Get enumeration by name"""
        return cls._parse(display_name, "display name", lambda item: item.name == display_name)
    
    @classmethod
    def _parse(cls: Type[T], value, description: str, predicate: Callable[[T], bool]) -> T:
        """Parse enumeration value"""
        matching_item = next((item for item in cls.get_all() if predicate(item)), None)
        
        if matching_item is None:
            raise ValueError(f"'{value}' is not a valid {description} in {cls.__name__}")
        
        return matching_item
    
    def __lt__(self, other: 'EnumBase') -> bool:
        return self._id < other._id


# Example Usage:
# class OrderStatus(EnumBase):
#     PENDING = None
#     CONFIRMED = None
#     SHIPPED = None
#     DELIVERED = None
# 
# OrderStatus.PENDING = OrderStatus(1, "Pending")
# OrderStatus.CONFIRMED = OrderStatus(2, "Confirmed")
# OrderStatus.SHIPPED = OrderStatus(3, "Shipped")
# OrderStatus.DELIVERED = OrderStatus(4, "Delivered")