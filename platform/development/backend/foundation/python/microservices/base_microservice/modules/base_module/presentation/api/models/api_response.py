from typing import Generic, TypeVar, Optional, List
from pydantic import BaseModel

T = TypeVar('T')


class ApiResponse(BaseModel, Generic[T]):
    """Standard API response wrapper"""
    success: bool
    data: Optional[T] = None
    message: Optional[str] = None
    errors: Optional[List[str]] = None
    
    @staticmethod
    def success_response(data: T, message: str = None) -> 'ApiResponse[T]':
        """Create success response"""
        return ApiResponse(
            success=True,
            data=data,
            message=message
        )
    
    @staticmethod
    def error_response(errors: List[str]) -> 'ApiResponse[T]':
        """Create error response"""
        return ApiResponse(
            success=False,
            errors=errors
        )