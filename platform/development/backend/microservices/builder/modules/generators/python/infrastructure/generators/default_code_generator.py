from pathlib import Path
import uuid

from development.backend.microservices.builder.modules.generation.python.domain.services.code_generator import CodeGenerator
from development.backend.microservices.builder.modules.generation.python.infrastructure.adapters.template_repository import TemplateRepository
from development.backend.microservices.builder.modules.generation.python.infrastructure.rendering.jinja_renderer import JinjaRenderer
from development.backend.microservices.builder.modules.generation.python.infrastructure.filesystem.file_writer import FileWriter


class DefaultCodeGenerator(CodeGenerator):

    def __init__(self):
        self.template_repository = TemplateRepository()
        self.renderer = JinjaRenderer()
        self.file_writer = FileWriter()

    async def generate(self, runtime: str, microservice_name: str):

        if runtime == "dotnet":
            await self._generate_dotnet(microservice_name)
        else:
            raise ValueError(f"Unsupported runtime: {runtime}")

    async def _generate_dotnet(self, microservice_name: str):

        project_root = Path(__file__).resolve().parents[6]

        base_path = (
            project_root
            / "implementation"
            / "backend"
            / "microservices"
            / microservice_name
        )

        src_path = base_path / "src"

        context = {
            "microservice_name": microservice_name,
            "GUID": str(uuid.uuid4()).upper()
        }

        # Generate Solution
        solution_template = self.template_repository.get_template(
            "backend/dotnet/solution.sln.j2"
        )

        rendered_solution = self.renderer.render(solution_template, context)

        self.file_writer.write(
            base_path / f"{microservice_name}.sln",
            rendered_solution
        )

        # Generate API Project
        api_path = src_path / f"{microservice_name}.Presentation"

        self._generate_project(
            "backend/dotnet/presentation/project.csproj.j2",
            api_path / f"{microservice_name}.Presentation.csproj",
            context
        )

        self._generate_project(
            "backend/dotnet/presentation/Program.cs.j2",
            api_path / "Program.cs",
            context
        )

        # Generate Domain Project
        domain_path = src_path / f"{microservice_name}.Domain"

        self._generate_project(
            "backend/dotnet/domain/project.csproj.j2",
            domain_path / f"{microservice_name}.Domain.csproj",
            context
        )

    def _generate_project(self, template_path, output_path, context):

        template = self.template_repository.get_template(template_path)
        rendered = self.renderer.render(template, context)
        self.file_writer.write(output_path, rendered)