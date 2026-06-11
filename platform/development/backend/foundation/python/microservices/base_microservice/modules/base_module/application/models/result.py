from typing import Generic, TypeVar, List, Optional
from dataclasses import dataclass, field

T = TypeVar('T')


@dataclass
class Error:
    """Error model"""
    message: str
    code: Optional[str] = None
    
    def __str__(self) -> str:
        return self.message


@dataclass
class Result:
    """Result pattern for operation outcomes"""
    is_success: bool
    errors: List[Error] = field(default_factory=list)
    
    @property
    def is_failure(self) -> bool:
        return not self.is_success
    
    @staticmethod
    def success() -> 'Result':
        """Create success result"""
        return Result(is_success=True)
    
    @staticmethod
    def failure(*errors: Error) -> 'Result':
        """Create failure result"""
        return Result(is_success=False, errors=list(errors))
    
    @staticmethod
    def failure_from_message(message: str) -> 'Result':
        """Create failure from message"""
        return Result(is_success=False, errors=[Error(message)])


@dataclass
class ResultWithData(Generic[T]):
    """Result with data payload"""
    is_success: bool
    data: Optional[T] = None
    errors: List[Error] = field(default_factory=list)
    
    @property
    def is_failure(self) -> bool:
        return not self.is_success
    
    @staticmethod
    def success(data: T) -> 'ResultWithData[T]':
        """Create success result with data"""
        return ResultWithData(is_success=True, data=data)
    
    @staticmethod
    def failure(*errors: Error) -> 'ResultWithData[T]':
        """Create failure result"""
        return ResultWithData(is_success=False, errors=list(errors))
    
    @staticmethod
    def failure_from_message(message: str) -> 'ResultWithData[T]':
        """Create failure from message"""
        return ResultWithData(is_success=False, errors=[Error(message)])