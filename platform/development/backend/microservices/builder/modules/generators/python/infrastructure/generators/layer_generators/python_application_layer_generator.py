from pathlib import Path
from typing import Dict, Any
import logging
from modules.generators.python.application.ports.template_engine import ITemplateEngine
from modules.generators.python.application.ports.file_system import IFileSystem

logger = logging.getLogger(__name__)


class PythonApplicationLayerGenerator:
    """Generates Python application layer (CQRS)"""
    
    def __init__(self, template_engine: ITemplateEngine, file_system: IFileSystem):
        self.template_engine = template_engine
        self.file_system = file_system
    
    def generate(
        self,
        microservice: 'Microservice',
        module: 'Module',
        output_path: Path
    ) -> int:
        """Generate application layer"""
        
        files_generated = 0
        module_name = module.code.value
        
        # Application path: src/modules/{module_name}/application/
        app_path = output_path / "src" / "modules" / self._snake_case(module_name) / "application"
        
        logger.info(f"Generating Python application layer for {module_name}")
        
        # Generate __init__.py files
        files_generated += self._generate_init_files(app_path)
        
        for aggregate in module.aggregates:
            # DTOs
            files_generated += self._generate_dtos(microservice, module, aggregate, app_path)
            
            # Commands
            files_generated += self._generate_commands(microservice, module, aggregate, app_path)
            
            # Queries
            files_generated += self._generate_queries(microservice, module, aggregate, app_path)
        
        logger.info(f"Application layer generated: {files_generated} files")
        
        return files_generated
    
    def _generate_init_files(self, app_path: Path) -> int:
        """Generate __init__.py files"""
        
        files = 0
        
        subdirs = [
            app_path,
            app_path / "dtos",
            app_path / "dtos" / "requests",
            app_path / "dtos" / "responses",
            app_path / "commands",
            app_path / "queries",
        ]
        
        for subdir in subdirs:
            init_file = subdir / "__init__.py"
            self.file_system.write_file(init_file, '"""Auto-generated module"""\n')
            files += 1
        
        return files
    
    def _generate_dtos(
        self,
        microservice,
        module,
        aggregate,
        app_path: Path
    ) -> int:
        """Generate DTOs"""
        
        files = 0
        
        aggregate_name = self._pascal_case(aggregate.code.value)
        module_name = self._snake_case(module.code.value)
        
        # Request DTOs
        request_dtos = {
            'create': self._generate_create_request_dto,
            'update': self._generate_update_request_dto,
        }
        
        for dto_type, generator in request_dtos.items():
            content = generator(aggregate, module_name)
            output_file = app_path / "dtos" / "requests" / f"{dto_type}_{self._snake_case(aggregate.code.value)}_request.py"
            self.file_system.write_file(output_file, content)
            files += 1
        
        # Response DTOs
        response_content = self._generate_response_dto(aggregate, module_name)
        output_file = app_path / "dtos" / "responses" / f"{self._snake_case(aggregate.code.value)}_response.py"
        self.file_system.write_file(output_file, response_content)
        files += 1
        
        return files
    
    def _generate_create_request_dto(self, aggregate, module_name: str) -> str:
        """Generate create request DTO"""
        
        aggregate_name = self._pascal_case(aggregate.code.value)
        
        # Get attributes
        fields = []
        for attr in aggregate.attributes:
            if not getattr(attr, 'is_primary_key', False):
                attr_name = self._snake_case(attr.code.value)
                attr_type = self._map_python_type(attr.type if hasattr(attr, 'type') else 'str')
                fields.append((attr_name, attr_type))
        
        content = f"""from pydantic import BaseModel, Field
from typing import Optional


class Create{aggregate_name}Request(BaseModel):
    \"\"\"Request to create {aggregate_name}\"\"\"
    
"""
        
        for field_name, field_type in fields:
            content += f"    {field_name}: {field_type}\n"
        
        content += """
    class Config:
        json_schema_extra = {
            "example": {
                # Add example values here
            }
        }
"""
        
        return content
    
    def _generate_update_request_dto(self, aggregate, module_name: str) -> str:
        """Generate update request DTO"""
        
        aggregate_name = self._pascal_case(aggregate.code.value)
        
        content = f"""from pydantic import BaseModel
from uuid import UUID


class Update{aggregate_name}Request(BaseModel):
    \"\"\"Request to update {aggregate_name}\"\"\"
    
    id: UUID
    # Add fields here
"""
        
        return content
    
    def _generate_response_dto(self, aggregate, module_name: str) -> str:
        """Generate response DTO"""
        
        aggregate_name = self._pascal_case(aggregate.code.value)
        
        content = f"""from pydantic import BaseModel
from uuid import UUID
from datetime import datetime
from typing import Optional


class {aggregate_name}Response(BaseModel):
    \"\"\"Response DTO for {aggregate_name}\"\"\"
    
    id: UUID
    created_at: datetime
    created_by: Optional[str] = None
    modified_at: Optional[datetime] = None
    modified_by: Optional[str] = None
    
    # Add entity-specific fields here
    
    class Config:
        from_attributes = True
"""
        
        return content
    
    def _generate_commands(
        self,
        microservice,
        module,
        aggregate,
        app_path: Path
    ) -> int:
        """Generate CQRS commands"""
        
        files = 0
        
        aggregate_name = self._pascal_case(aggregate.code.value)
        module_name = self._snake_case(module.code.value)
        
        commands = ['Create', 'Update', 'Delete']
        
        for command_type in commands:
            command_path = app_path / "commands" / f"{self._snake_case(command_type)}_{self._snake_case(aggregate.code.value)}"
            
            # Command
            command_content = self._generate_command(command_type, aggregate, module_name)
            output_file = command_path / f"{self._snake_case(command_type)}_{self._snake_case(aggregate.code.value)}_command.py"
            self.file_system.write_file(output_file, command_content)
            files += 1
            
            # Handler
            handler_content = self._generate_command_handler(command_type, aggregate, module_name)
            output_file = command_path / f"{self._snake_case(command_type)}_{self._snake_case(aggregate.code.value)}_handler.py"
            self.file_system.write_file(output_file, handler_content)
            files += 1
            
            # __init__.py
            init_file = command_path / "__init__.py"
            self.file_system.write_file(init_file, '"""Auto-generated module"""\n')
            files += 1
        
        return files
    
    def _generate_command(self, command_type: str, aggregate, module_name: str) -> str:
        """Generate command class"""
        
        aggregate_name = self._pascal_case(aggregate.code.value)
        
        if command_type == 'Create':
            return f"""from application.interfaces.command import ICommandWithResponse
from application.models.result import ResultWithData
from uuid import UUID


class Create{aggregate_name}Command(ICommandWithResponse[ResultWithData[UUID]]):
    \"\"\"Command to create {aggregate_name}\"\"\"
    
    def __init__(self, **kwargs):
        # Add command properties here
        pass
"""
        elif command_type == 'Update':
            return f"""from application.interfaces.command import ICommandWithResponse
from application.models.result import Result
from uuid import UUID


class Update{aggregate_name}Command(ICommandWithResponse[Result]):
    \"\"\"Command to update {aggregate_name}\"\"\"
    
    def __init__(self, id: UUID, **kwargs):
        self.id = id
        # Add command properties here
"""
        else:  # Delete
            return f"""from application.interfaces.command import ICommandWithResponse
from application.models.result import Result
from uuid import UUID


class Delete{aggregate_name}Command(ICommandWithResponse[Result]):
    \"\"\"Command to delete {aggregate_name}\"\"\"
    
    def __init__(self, id: UUID):
        self.id = id
"""
    
    def _generate_command_handler(self, command_type: str, aggregate, module_name: str) -> str:
        """Generate command handler"""
        
        aggregate_name = self._pascal_case(aggregate.code.value)
        snake_aggregate = self._snake_case(aggregate.code.value)
        
        return f"""from application.interfaces.command_handler import ICommandHandlerWithResponse
from application.models.result import Result, ResultWithData
from {module_name}.application.commands.{self._snake_case(command_type)}_{snake_aggregate}.{self._snake_case(command_type)}_{snake_aggregate}_command import {command_type}{aggregate_name}Command
from {module_name}.domain.entities.{snake_aggregate} import {aggregate_name}
from {module_name}.domain.repositories.i_{snake_aggregate}_repository import I{aggregate_name}Repository
from uuid import UUID


class {command_type}{aggregate_name}Handler(ICommandHandlerWithResponse[{command_type}{aggregate_name}Command, {'ResultWithData[UUID]' if command_type == 'Create' else 'Result'}]):
    \"\"\"Handler for {command_type}{aggregate_name}Command\"\"\"
    
    def __init__(self, repository: I{aggregate_name}Repository):
        self._repository = repository
    
    async def handle(self, command: {command_type}{aggregate_name}Command) -> {'ResultWithData[UUID]' if command_type == 'Create' else 'Result'}:
        \"\"\"Handle {command_type.lower()} {aggregate_name}\"\"\"
        
        try:
            {'# Create entity' if command_type == 'Create' else '# Update/delete logic here'}
            {'entity = ' + aggregate_name + '.create()' if command_type == 'Create' else ''}
            {'await self._repository.add(entity)' if command_type == 'Create' else ''}
            {'await self._repository.save_changes()' if command_type == 'Create' else ''}
            
            {'return ResultWithData.success(entity.id)' if command_type == 'Create' else 'return Result.success()'}
        
        except Exception as e:
            {'return ResultWithData.failure_from_message(str(e))' if command_type == 'Create' else 'return Result.failure_from_message(str(e))'}
"""
    
    def _generate_queries(
        self,
        microservice,
        module,
        aggregate,
        app_path: Path
    ) -> int:
        """Generate CQRS queries"""
        
        files = 0
        
        aggregate_name = self._pascal_case(aggregate.code.value)
        module_name = self._snake_case(module.code.value)
        
        queries = ['GetById', 'GetList']
        
        for query_type in queries:
            query_path = app_path / "queries" / f"{self._snake_case(query_type)}_{self._snake_case(aggregate.code.value)}"
            
            # Query
            query_content = self._generate_query(query_type, aggregate, module_name)
            output_file = query_path / f"{self._snake_case(query_type)}_{self._snake_case(aggregate.code.value)}_query.py"
            self.file_system.write_file(output_file, query_content)
            files += 1
            
            # Handler
            handler_content = self._generate_query_handler(query_type, aggregate, module_name)
            output_file = query_path / f"{self._snake_case(query_type)}_{self._snake_case(aggregate.code.value)}_handler.py"
            self.file_system.write_file(output_file, handler_content)
            files += 1
            
            # __init__.py
            init_file = query_path / "__init__.py"
            self.file_system.write_file(init_file, '"""Auto-generated module"""\n')
            files += 1
        
        return files
    
    def _generate_query(self, query_type: str, aggregate, module_name: str) -> str:
        """Generate query class"""
        
        aggregate_name = self._pascal_case(aggregate.code.value)
        
        if query_type == 'GetById':
            return f"""from application.interfaces.query import IQuery
from application.models.result import ResultWithData
from {module_name}.application.dtos.responses.{self._snake_case(aggregate.code.value)}_response import {aggregate_name}Response
from uuid import UUID


class GetById{aggregate_name}Query(IQuery[ResultWithData[{aggregate_name}Response]]):
    \"\"\"Query to get {aggregate_name} by ID\"\"\"
    
    def __init__(self, id: UUID):
        self.id = id
"""
        else:  # GetList
            return f"""from application.interfaces.query import IQuery
from application.models.paged_result import PagedResult
from {module_name}.application.dtos.responses.{self._snake_case(aggregate.code.value)}_response import {aggregate_name}Response


class GetList{aggregate_name}Query(IQuery[PagedResult[{aggregate_name}Response]]):
    \"\"\"Query to get list of {aggregate_name}s\"\"\"
    
    def __init__(self, page_number: int = 1, page_size: int = 10):
        self.page_number = page_number
        self.page_size = page_size
"""
    
    def _generate_query_handler(self, query_type: str, aggregate, module_name: str) -> str:
        """Generate query handler"""
        
        aggregate_name = self._pascal_case(aggregate.code.value)
        snake_aggregate = self._snake_case(aggregate.code.value)
        
        return f"""from application.interfaces.query_handler import IQueryHandler
from {module_name}.application.queries.{self._snake_case(query_type)}_{snake_aggregate}.{self._snake_case(query_type)}_{snake_aggregate}_query import {query_type}{aggregate_name}Query
from {module_name}.domain.repositories.i_{snake_aggregate}_repository import I{aggregate_name}Repository


class {query_type}{aggregate_name}Handler(IQueryHandler[{query_type}{aggregate_name}Query, any]):
    \"\"\"Handler for {query_type}{aggregate_name}Query\"\"\"
    
    def __init__(self, repository: I{aggregate_name}Repository):
        self._repository = repository
    
    async def handle(self, query: {query_type}{aggregate_name}Query):
        \"\"\"Handle query\"\"\"
        
        # Implementation here
        pass
"""
    
    # Helper methods
    
    @staticmethod
    def _snake_case(text: str) -> str:
        import re
        s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', text.replace('-', '_'))
        return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower()
    
    @staticmethod
    def _pascal_case(text: str) -> str:
        return ''.join(word.capitalize() for word in text.replace('-', '_').split('_'))
    
    @staticmethod
    def _map_python_type(attr_type: str) -> str:
        type_mapping = {
            'string': 'str',
            'int': 'int',
            'decimal': 'float',
            'bool': 'bool',
            'date': 'datetime',
            'datetime': 'datetime',
            'guid': 'UUID',
        }
        return type_mapping.get(attr_type.lower() if hasattr(attr_type, 'lower') else str(attr_type), 'str')