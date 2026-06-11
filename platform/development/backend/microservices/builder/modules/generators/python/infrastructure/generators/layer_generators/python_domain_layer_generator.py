from pathlib import Path
from typing import Dict, Any
import logging
from modules.generators.python.application.ports.template_engine import ITemplateEngine
from modules.generation.python.application.ports.file_system import IFileSystem

logger = logging.getLogger(__name__)


class PythonDomainLayerGenerator:
    """Generates Python domain layer from templates"""
    
    def __init__(self, template_engine: ITemplateEngine, file_system: IFileSystem):
        self.template_engine = template_engine
        self.file_system = file_system
    
    def generate(
        self,
        microservice: 'Microservice',
        module: 'Module',
        output_path: Path
    ) -> int:
        """Generate domain layer"""
        
        files_generated = 0
        module_name = module.code.value
        
        # Domain path: src/modules/{module_name}/domain/
        domain_path = output_path / "src" / "modules" / self._snake_case(module_name) / "domain"
        
        logger.info(f"Generating Python domain layer for {module_name} at {domain_path}")
        
        # Generate __init__.py files
        files_generated += self._generate_init_files(domain_path)
        
        # Generate requirements.txt
        files_generated += self._generate_requirements(microservice, module, output_path)
        
        # Generate entities for each aggregate
        for aggregate in module.aggregates:
            files_generated += self._generate_aggregate(microservice, module, aggregate, domain_path)
            files_generated += self._generate_entities(microservice, module, aggregate, domain_path)
            files_generated += self._generate_value_objects(microservice, module, aggregate, domain_path)
            files_generated += self._generate_enums(microservice, module, aggregate, domain_path)
            files_generated += self._generate_events(microservice, module, aggregate, domain_path)
            files_generated += self._generate_repository_interface(microservice, module, aggregate, domain_path)
            files_generated += self._generate_specifications(microservice, module, aggregate, domain_path)
        
        logger.info(f"Domain layer generated: {files_generated} files")
        
        return files_generated
    
    def _generate_init_files(self, domain_path: Path) -> int:
        """Generate __init__.py files for package structure"""
        
        files = 0
        
        # Create directory structure
        subdirs = [
            domain_path,
            domain_path / "entities",
            domain_path / "value_objects",
            domain_path / "enums",
            domain_path / "events",
            domain_path / "repositories",
            domain_path / "specifications"
        ]
        
        for subdir in subdirs:
            init_file = subdir / "__init__.py"
            self.file_system.write_file(init_file, '"""Auto-generated module"""\n')
            files += 1
        
        return files
    
    def _generate_requirements(self, microservice, module, output_path: Path) -> int:
        """Generate requirements.txt with foundation packages"""
        
        requirements = """# Foundation packages
domain>=1.0.0
application>=1.0.0
infrastructure>=1.0.0
presentation>=1.0.0

# Core dependencies
pydantic>=2.5.0
fastapi>=0.109.0
sqlalchemy>=2.0.0
alembic>=1.13.0
"""
        
        requirements_file = output_path / "requirements.txt"
        self.file_system.write_file(requirements_file, requirements)
        
        return 1
    
    def _generate_aggregate(
        self,
        microservice,
        module,
        aggregate,
        domain_path: Path
    ) -> int:
        """Generate aggregate root entity"""
        
        context = {
            'microservice': microservice,
            'microservice_name': microservice.code.value,
            'module': module,
            'module_name': module.code.value,
            'aggregate': aggregate,
            'aggregate_name': aggregate.code.value
        }
        
        # Use template if exists, otherwise generate from context
        template_content = self._generate_aggregate_template(context)
        
        output_file = domain_path / "entities" / f"{self._snake_case(aggregate.code.value)}.py"
        self.file_system.write_file(output_file, template_content)
        
        return 1
    
    def _generate_aggregate_template(self, context: Dict[str, Any]) -> str:
        """Generate aggregate Python code"""
        
        aggregate = context['aggregate']
        aggregate_name = self._pascal_case(aggregate.code.value)
        module_name = self._snake_case(context['module_name'])
        
        # Get attributes
        attributes = []
        for attr in aggregate.attributes:
            if not getattr(attr, 'is_primary_key', False):
                attr_name = self._snake_case(attr.code.value)
                attr_type = self._map_python_type(attr.type if hasattr(attr, 'type') else 'str')
                attributes.append((attr_name, attr_type))
        
        # Generate imports
        imports = f"""from typing import Optional
from uuid import UUID
from datetime import datetime
from domain.base.aggregate_root import AggregateRoot
from {module_name}.domain.events.{self._snake_case(aggregate.code.value)}_events import (
    {aggregate_name}CreatedEvent,
    {aggregate_name}UpdatedEvent,
    {aggregate_name}DeletedEvent
)
"""
        
        # Generate class
        class_def = f"""

class {aggregate_name}(AggregateRoot):
    \"\"\"
    {aggregate.localization.get_label('en') if hasattr(aggregate, 'localization') else aggregate_name}
    \"\"\"
    
    def __init__(self, id: UUID = None):
        super().__init__(id)
        
        # Properties
"""
        
        # Add attributes
        for attr_name, attr_type in attributes:
            class_def += f"        self.{attr_name}: Optional[{attr_type}] = None\n"
        
        # Add factory method
        factory_params = ", ".join([f"{attr[0]}: {attr[1]}" for attr in attributes if attr[0] != 'id'])
        
        class_def += f"""
    @staticmethod
    def create({factory_params}) -> '{aggregate_name}':
        \"\"\"Factory method to create {aggregate_name}\"\"\"
        {self._snake_case(aggregate_name)} = {aggregate_name}()
        
"""
        
        # Set attributes in factory
        for attr_name, _ in attributes:
            class_def += f"        {self._snake_case(aggregate_name)}.{attr_name} = {attr_name}\n"
        
        # Add domain event
        class_def += f"""
        # Raise domain event
        {self._snake_case(aggregate_name)}.add_domain_event(
            {aggregate_name}CreatedEvent({self._snake_case(aggregate_name)}.id)
        )
        
        return {self._snake_case(aggregate_name)}
    
    def update(self, {factory_params}) -> None:
        \"\"\"Update {aggregate_name}\"\"\"
"""
        
        # Update attributes
        for attr_name, _ in attributes:
            class_def += f"        self.{attr_name} = {attr_name}\n"
        
        class_def += f"""
        # Raise domain event
        self.add_domain_event({aggregate_name}UpdatedEvent(self.id))
    
    def delete(self, deleted_by: str) -> None:
        \"\"\"Soft delete {aggregate_name}\"\"\"
        super().delete(deleted_by)
        
        # Raise domain event
        self.add_domain_event({aggregate_name}DeletedEvent(self.id))
"""
        
        return imports + class_def
    
    def _generate_entities(
        self,
        microservice,
        module,
        aggregate,
        domain_path: Path
    ) -> int:
        """Generate child entities"""
        
        files = 0
        
        # For now, skip child entities if not defined
        if not hasattr(aggregate, 'entities') or not aggregate.entities:
            return 0
        
        for entity in aggregate.entities:
            context = {
                'microservice': microservice,
                'module': module,
                'aggregate': aggregate,
                'entity': entity
            }
            
            template_content = self._generate_entity_template(context)
            
            output_file = domain_path / "entities" / f"{self._snake_case(entity.code.value)}.py"
            self.file_system.write_file(output_file, template_content)
            files += 1
        
        return files
    
    def _generate_entity_template(self, context: Dict[str, Any]) -> str:
        """Generate entity Python code"""
        
        entity = context['entity']
        entity_name = self._pascal_case(entity.code.value)
        
        return f"""from typing import Optional
from uuid import UUID
from domain.base.entity import GuidEntity


class {entity_name}(GuidEntity):
    \"\"\"
    {entity.localization.get_label('en') if hasattr(entity, 'localization') else entity_name}
    \"\"\"
    
    def __init__(self, id: UUID = None):
        super().__init__(id)
        
        # Add properties here
        pass
"""
    
    def _generate_value_objects(
        self,
        microservice,
        module,
        aggregate,
        domain_path: Path
    ) -> int:
        """Generate value objects"""
        
        files = 0
        
        if not hasattr(aggregate, 'value_objects') or not aggregate.value_objects:
            return 0
        
        for vo in aggregate.value_objects:
            context = {
                'microservice': microservice,
                'module': module,
                'aggregate': aggregate,
                'value_object': vo
            }
            
            template_content = self._generate_value_object_template(context)
            
            output_file = domain_path / "value_objects" / f"{self._snake_case(vo.code.value)}.py"
            self.file_system.write_file(output_file, template_content)
            files += 1
        
        return files
    
    def _generate_value_object_template(self, context: Dict[str, Any]) -> str:
        """Generate value object Python code"""
        
        vo = context['value_object']
        vo_name = self._pascal_case(vo.code.value)
        
        return f"""from typing import Iterable, Any
from domain.base.value_object import ValueObject


class {vo_name}(ValueObject):
    \"\"\"
    {vo.localization.get_label('en') if hasattr(vo, 'localization') else vo_name}
    \"\"\"
    
    def __init__(self, value: str):
        self.value = value
    
    def get_equality_components(self) -> Iterable[Any]:
        yield self.value
    
    def __str__(self) -> str:
        return self.value
"""
    
    def _generate_enums(
        self,
        microservice,
        module,
        aggregate,
        domain_path: Path
    ) -> int:
        """Generate enums"""
        
        files = 0
        
        if not hasattr(aggregate, 'enums') or not aggregate.enums:
            return 0
        
        for enum in aggregate.enums:
            context = {
                'microservice': microservice,
                'module': module,
                'aggregate': aggregate,
                'enum': enum
            }
            
            template_content = self._generate_enum_template(context)
            
            output_file = domain_path / "enums" / f"{self._snake_case(enum.code.value)}.py"
            self.file_system.write_file(output_file, template_content)
            files += 1
        
        return files
    
    def _generate_enum_template(self, context: Dict[str, Any]) -> str:
        """Generate enum Python code"""
        
        enum = context['enum']
        enum_name = self._pascal_case(enum.code.value)
        
        return f"""from domain.base.enumeration import Enumeration


class {enum_name}(Enumeration):
    \"\"\"
    {enum.localization.get_label('en') if hasattr(enum, 'localization') else enum_name}
    \"\"\"
    
    # Define enum values here
    # Example:
    # PENDING = None
    # ACTIVE = None
    # COMPLETED = None


# Initialize enum values
# {enum_name}.PENDING = {enum_name}(1, "Pending")
# {enum_name}.ACTIVE = {enum_name}(2, "Active")
# {enum_name}.COMPLETED = {enum_name}(3, "Completed")
"""
    
    def _generate_events(
        self,
        microservice,
        module,
        aggregate,
        domain_path: Path
    ) -> int:
        """Generate domain events"""
        
        aggregate_name = self._pascal_case(aggregate.code.value)
        module_name = self._snake_case(module.code.value)
        
        events_content = f"""from uuid import UUID
from domain.base.domain_event import DomainEventBase


class {aggregate_name}CreatedEvent(DomainEventBase):
    \"\"\"Event raised when {aggregate_name} is created\"\"\"
    
    def __init__(self, aggregate_id: UUID):
        super().__init__()
        self.aggregate_id = aggregate_id


class {aggregate_name}UpdatedEvent(DomainEventBase):
    \"\"\"Event raised when {aggregate_name} is updated\"\"\"
    
    def __init__(self, aggregate_id: UUID):
        super().__init__()
        self.aggregate_id = aggregate_id


class {aggregate_name}DeletedEvent(DomainEventBase):
    \"\"\"Event raised when {aggregate_name} is deleted\"\"\"
    
    def __init__(self, aggregate_id: UUID):
        super().__init__()
        self.aggregate_id = aggregate_id
"""
        
        output_file = domain_path / "events" / f"{self._snake_case(aggregate.code.value)}_events.py"
        self.file_system.write_file(output_file, events_content)
        
        return 1
    
    def _generate_repository_interface(
        self,
        microservice,
        module,
        aggregate,
        domain_path: Path
    ) -> int:
        """Generate repository interface"""
        
        aggregate_name = self._pascal_case(aggregate.code.value)
        module_name = self._snake_case(module.code.value)
        
        repository_content = f"""from abc import ABC
from typing import List, Optional
from uuid import UUID
from domain.interfaces.repository import IRepository
from {module_name}.domain.entities.{self._snake_case(aggregate.code.value)} import {aggregate_name}


class I{aggregate_name}Repository(IRepository[{aggregate_name}], ABC):
    \"\"\"Repository interface for {aggregate_name}\"\"\"
    
    async def get_by_code(self, code: str) -> Optional[{aggregate_name}]:
        \"\"\"Get {aggregate_name} by code\"\"\"
        pass
    
    async def get_active(self) -> List[{aggregate_name}]:
        \"\"\"Get all active {aggregate_name}s\"\"\"
        pass
"""
        
        output_file = domain_path / "repositories" / f"i_{self._snake_case(aggregate.code.value)}_repository.py"
        self.file_system.write_file(output_file, repository_content)
        
        return 1
    
    def _generate_specifications(
        self,
        microservice,
        module,
        aggregate,
        domain_path: Path
    ) -> int:
        """Generate specifications"""
        
        aggregate_name = self._pascal_case(aggregate.code.value)
        module_name = self._snake_case(module.code.value)
        
        spec_content = f"""from typing import Callable
from {module_name}.domain.entities.{self._snake_case(aggregate.code.value)} import {aggregate_name}


class {aggregate_name}Specification:
    \"\"\"Specifications for {aggregate_name}\"\"\"
    
    @staticmethod
    def is_active() -> Callable[[{aggregate_name}], bool]:
        \"\"\"Specification for active {aggregate_name}s\"\"\"
        return lambda entity: not entity.is_deleted
    
    @staticmethod
    def created_after(date) -> Callable[[{aggregate_name}], bool]:
        \"\"\"Specification for {aggregate_name}s created after date\"\"\"
        return lambda entity: entity.created_at > date
"""
        
        output_file = domain_path / "specifications" / f"{self._snake_case(aggregate.code.value)}_specification.py"
        self.file_system.write_file(output_file, spec_content)
        
        return 1
    
    # Helper methods
    
    @staticmethod
    def _snake_case(text: str) -> str:
        """Convert to snake_case"""
        import re
        s1 = re.sub('(.)([A-Z][a-z]+)', r'\1_\2', text.replace('-', '_'))
        return re.sub('([a-z0-9])([A-Z])', r'\1_\2', s1).lower()
    
    @staticmethod
    def _pascal_case(text: str) -> str:
        """Convert to PascalCase"""
        return ''.join(word.capitalize() for word in text.replace('-', '_').split('_'))
    
    @staticmethod
    def _map_python_type(attr_type: str) -> str:
        """Map metadata type to Python type"""
        type_mapping = {
            'string': 'str',
            'int': 'int',
            'long': 'int',
            'decimal': 'float',
            'bool': 'bool',
            'boolean': 'bool',
            'date': 'datetime',
            'datetime': 'datetime',
            'guid': 'UUID',
            'uuid': 'UUID',
        }
        return type_mapping.get(attr_type.lower() if hasattr(attr_type, 'lower') else str(attr_type), 'str')