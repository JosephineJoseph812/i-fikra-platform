from pathlib import Path
from typing import Dict, Any
import logging
import time
from modules.generators.python.domain.services.code_generator import ICodeGenerator
from modules.generators.python.application.ports.template_engine import ITemplateEngine
from modules.generators.python.application.ports.file_system import IFileSystem
from modules.generators.python.infrastructure.generators.layer_generators.python_domain_layer_generator import PythonDomainLayerGenerator
from modules.generators.python.infrastructure.generators.layer_generators.python_application_layer_generator import PythonApplicationLayerGenerator
from modules.generators.python.infrastructure.generators.layer_generators.python_infrastructure_layer_generator import PythonInfrastructureLayerGenerator
from modules.generators.python.infrastructure.generators.layer_generators.python_presentation_layer_generator import PythonPresentationLayerGenerator

logger = logging.getLogger(__name__)


class PythonGenerator(ICodeGenerator):
    """Complete Python solution generator"""
    
    def __init__(
        self,
        template_engine: ITemplateEngine,
        file_system: IFileSystem
    ):
        self.template_engine = template_engine
        self.file_system = file_system
        
        # Layer generators
        self.domain_generator = PythonDomainLayerGenerator(template_engine, file_system)
        self.application_generator = PythonApplicationLayerGenerator(template_engine, file_system)
        self.infrastructure_generator = PythonInfrastructureLayerGenerator(template_engine, file_system)
        self.presentation_generator = PythonPresentationLayerGenerator(template_engine, file_system)
    
    async def generate(
        self,
        microservice: 'Microservice',
        output_path: Path,
        options: Dict[str, Any] = None
    ) -> Dict[str, Any]:
        """Generate complete Python solution"""
        
        start_time = time.time()
        
        logger.info(f"Starting Python generation for {microservice.code.value}")
        
        output_path = Path(output_path)
        files_generated = 0
        
        try:
            # Step 1: Generate project structure
            files_generated += self._generate_project_structure(microservice, output_path)
            
            # Step 2: Generate each module
            for module in microservice.modules:
                logger.info(f"Generating module: {module.code.value}")
                
                # Domain layer
                files_generated += self.domain_generator.generate(microservice, module, output_path)
                
                # Application layer
                files_generated += self.application_generator.generate(microservice, module, output_path)
                
                # Infrastructure layer
                files_generated += self.infrastructure_generator.generate(microservice, module, output_path)
                
                # Presentation layer
                files_generated += self.presentation_generator.generate(microservice, module, output_path)
            
            # Step 3: Generate main application entry point
            files_generated += self._generate_main_app(microservice, output_path)
            
            duration_ms = int((time.time() - start_time) * 1000)
            
            logger.info(f"✅ Python generation complete: {files_generated} files in {duration_ms}ms")
            
            return {
                "success": True,
                "files_generated": files_generated,
                "output_path": str(output_path),
                "duration_ms": duration_ms
            }
            
        except Exception as e:
            logger.error(f"❌ Python generation failed: {str(e)}", exc_info=True)
            return {
                "success": False,
                "error": str(e),
                "files_generated": files_generated
            }
    
    def _generate_project_structure(self, microservice, output_path: Path) -> int:
        """Generate basic project structure"""
        
        files = 0
        
        # Create src directory
        src_path = output_path / "src"
        self.file_system.create_directory(src_path)
        
        # Create modules directory
        modules_path = src_path / "modules"
        self.file_system.create_directory(modules_path)
        
        # Generate README
        readme_content = f"""# {microservice.code.value.title().replace('-', ' ')}

"""