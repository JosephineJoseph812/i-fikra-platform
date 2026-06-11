from pathlib import Path
import logging
from modules.generators.python.application.ports.template_engine import ITemplateEngine
from modules.generators.python.application.ports.file_system import IFileSystem

logger = logging.getLogger(__name__)


class PythonPresentationLayerGenerator:
    """Generates Python presentation layer (FastAPI)"""
    
    def __init__(self, template_engine: ITemplateEngine, file_system: IFileSystem):
        self.template_engine = template_engine
        self.file_system = file_system
    
    def generate(
        self,
        microservice: 'Microservice',
        module: 'Module',
        output_path: Path
    ) -> int:
        """Generate presentation layer"""
        
        files_generated = 0
        module_name = module.code.value
        
        pres_path = output_path / "src" / "modules" / self._snake_case(module_name) / "presentation"
        
        logger.info(f"Generating Python presentation layer for {module_name}")
        
        # Generate __init__.py files
        files_generated += self._generate_init_files(pres_path)
        
        for aggregate in module.aggregates:
            # Controller
            files_generated += self._generate_controller(microservice, module, aggregate, pres_path)
        
        logger.info(f"Presentation layer generated: {files_generated} files")
        
        return files_generated
    
    def _generate_init_files(self, pres_path: Path) -> int:
        """Generate __init__.py files"""
        
        files = 0
        
        subdirs = [
            pres_path,
            pres_path / "api",
            pres_path / "api" / "controllers",
        ]
        
        for subdir in subdirs:
            init_file = subdir / "__init__.py"
            self.file_system.write_file(init_file, '"""Auto-generated module"""\n')
            files += 1
        
        return files
    
    def _generate_controller(
        self,
        microservice,
        module,
        aggregate,
        pres_path: Path
    ) -> int:
        """Generate FastAPI controller"""
        
        aggregate_name = self._pascal_case(aggregate.code.value)
        module_name = self._snake_case(module.code.value)
        snake_aggregate = self._snake_case(aggregate.code.value)
        
        content = f"""from fastapi import APIRouter, HTTPException, status, Depends
from uuid import UUID
from typing import List
from presentation.controllers.api_controller_base import ApiControllerBase
from {module_name}.application.commands.create_{snake_aggregate}.create_{snake_aggregate}_command import Create{aggregate_name}Command
from {module_name}.application.commands.create_{snake_aggregate}.create_{snake_aggregate}_handler import Create{aggregate_name}Handler
from {module_name}.application.queries.get_by_id_{snake_aggregate}.get_by_id_{snake_aggregate}_query import GetById{aggregate_name}Query
from {module_name}.application.queries.get_by_id_{snake_aggregate}.get_by_id_{snake_aggregate}_handler import GetById{aggregate_name}Handler
from {module_name}.application.dtos.requests.create_{snake_aggregate}_request import Create{aggregate_name}Request
from {module_name}.application.dtos.responses.{snake_aggregate}_response import {aggregate_name}Response


class {aggregate_name}Controller(ApiControllerBase):
    \"\"\"Controller for {aggregate_name} management\"\"\"
    
    def __init__(self):
        super().__init__(prefix="/{snake_aggregate}s", tags=["{aggregate_name}"])
        self._register_routes()
    
    def _register_routes(self):
        \"\"\"Register all routes\"\"\"
        
        @self.router.post("/", response_model={aggregate_name}Response, status_code=status.HTTP_201_CREATED)
        async def create(request: Create{aggregate_name}Request):
            \"\"\"Create new {aggregate_name}\"\"\"
            
            # Create command
            command = Create{aggregate_name}Command(**request.dict())
            
            # Execute via handler
            handler = Create{aggregate_name}Handler(repository=None)  # TODO: Inject repository
            result = await handler.handle(command)
            
            if result.is_success:
                return result.data
            else:
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=str(result.errors)
                )
        
        @self.router.get("/{{id}}", response_model={aggregate_name}Response)
        async def get_by_id(id: UUID):
            \"\"\"Get {aggregate_name} by ID\"\"\"
            
            query = GetById{aggregate_name}Query(id)
            handler = GetById{aggregate_name}Handler(repository=None)  # TODO: Inject repository
            result = await handler.handle(query)
            
            if result.is_success:
                return result.data
            else:
                raise HTTPException(
                    status_code=status.HTTP_404_NOT_FOUND,
                    detail="{aggregate_name} not found"
                )
        
        @self.router.get("/", response_model=List[{aggregate_name}Response])
        async def get_all():
            \"\"\"Get all {aggregate_name}s\"\"\"
            # Implementation here
            return []


# Create router instance
{snake_aggregate}_controller = {aggregate_name}Controller()
router = {snake_aggregate}_controller.router
"""
        
        output_file = pres_path / "api" / "controllers" / f"{snake_aggregate}_controller.py"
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