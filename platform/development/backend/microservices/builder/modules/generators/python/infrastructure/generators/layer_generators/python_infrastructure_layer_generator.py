from pathlib import Path
import logging
from modules.generators.python.application.ports.template_engine import ITemplateEngine
from modules.generators.python.application.ports.file_system import IFileSystem

logger = logging.getLogger(__name__)


class PythonInfrastructureLayerGenerator:
    """Generates Python infrastructure layer"""
    
    def __init__(self, template_engine: ITemplateEngine, file_system: IFileSystem):
        self.template_engine = template_engine
        self.file_system = file_system
    
    def generate(
        self,
        microservice: 'Microservice',
        module: 'Module',
        output_path: Path
    ) -> int:
        """Generate infrastructure layer"""
        
        files_generated = 0
        module_name = module.code.value
        
        infra_path = output_path / "src" / "modules" / self._snake_case(module_name) / "infrastructure"
        
        logger.info(f"Generating Python infrastructure layer for {module_name}")
        
        # Generate __init__.py files
        files_generated += self._generate_init_files(infra_path)
        
        for aggregate in module.aggregates:
            # Repository implementation
            files_generated += self._generate_repository(microservice, module, aggregate, infra_path)
        
        # Database context
        files_generated += self._generate_db_context(microservice, module, infra_path)
        
        logger.info(f"Infrastructure layer generated: {files_generated} files")
        
        return files_generated
    
    def _generate_init_files(self, infra_path: Path) -> int:
        """Generate __init__.py files"""
        
        files = 0
        
        subdirs = [
            infra_path,
            infra_path / "persistence",
            infra_path / "persistence" / "repositories",
        ]
        
        for subdir in subdirs:
            init_file = subdir / "__init__.py"
            self.file_system.write_file(init_file, '"""Auto-generated module"""\n')
            files += 1
        
        return files
    
    def _generate_repository(
        self,
        microservice,
        module,
        aggregate,
        infra_path: Path
    ) -> int:
        """Generate repository implementation"""
        
        aggregate_name = self._pascal_case(aggregate.code.value)
        module_name = self._snake_case(module.code.value)
        snake_aggregate = self._snake_case(aggregate.code.value)
        
        content = f"""from typing import List, Optional
from uuid import UUID
from infrastructure.persistence.repository_base import RepositoryBase
from {module_name}.domain.entities.{snake_aggregate} import {aggregate_name}
from {module_name}.domain.repositories.i_{snake_aggregate}_repository import I{aggregate_name}Repository


class {aggregate_name}Repository(RepositoryBase[{aggregate_name}], I{aggregate_name}Repository):
    \"\"\"Repository implementation for {aggregate_name}\"\"\"
    
    def __init__(self, db_context):
        super().__init__(db_context)
    
    async def get_by_code(self, code: str) -> Optional[{aggregate_name}]:
        \"\"\"Get {aggregate_name} by code\"\"\"
        # Implementation using SQLAlchemy
        pass
    
    async def get_active(self) -> List[{aggregate_name}]:
        \"\"\"Get all active {aggregate_name}s\"\"\"
        # Filter by is_deleted = False
        pass
"""
        
        output_file = infra_path / "persistence" / "repositories" / f"{snake_aggregate}_repository.py"
        self.file_system.write_file(output_file, content)
        
        return 1
    
    def _generate_db_context(
        self,
        microservice,
        module,
        infra_path: Path
    ) -> int:
        """Generate database context (SQLAlchemy)"""
        
        module_name = self._snake_case(module.code.value)
        
        content = f"""from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine, async_sessionmaker
from sqlalchemy.orm import DeclarativeBase


class Base(DeclarativeBase):
    pass


class {self._pascal_case(module_name)}DbContext:
    \"\"\"Database context for {module_name} module\"\"\"
    
    def __init__(self, connection_string: str):
        self.engine = create_async_engine(connection_string, echo=True)
        self.session_factory = async_sessionmaker(
            self.engine,
            class_=AsyncSession,
            expire_on_commit=False
        )
    
    async def get_session(self) -> AsyncSession:
        \"\"\"Get database session\"\"\"
        async with self.session_factory() as session:
            yield session
"""
        
        output_file = infra_path / "persistence" / "db_context.py"
        self.file_system.write_file(output_file, content)
        
        return 1
    
    @staticmethod
    def _snake_case(text: str) -> str:
        import re
        s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', text.replace('-', '_'))
        return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower()
    
    @staticmethod
    def _pascal_case(text: str) -> str:
        return ''.join(word.capitalize() for word in text.replace('-', '_').split('_'))