from typing import Generic, TypeVar, List
from dataclasses import dataclass
import math

T = TypeVar('T')


@dataclass
class PagedResult(Generic[T]):
    """Paginated result for list queries"""
    items: List[T]
    page_number: int
    page_size: int
    total_count: int
    
    @property
    def total_pages(self) -> int:
        """Calculate total pages"""
        return math.ceil(self.total_count / self.page_size) if self.page_size > 0 else 0
    
    @property
    def has_previous_page(self) -> bool:
        """Check if previous page exists"""
        return self.page_number > 1
    
    @property
    def has_next_page(self) -> bool:
        """Check if next page exists"""
        return self.page_number < self.total_pages