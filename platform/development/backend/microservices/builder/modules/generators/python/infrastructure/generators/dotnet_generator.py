from development.backend.microservices.builder.modules.generation.python.infrastructure.engines.template_engine import TemplateEngine
from development.backend.microservices.builder.modules.generation.python.infrastructure.filesystem.file_writer import FileWriter



class DotNetGenerator:

    def __init__(self):

        self.template_engine = TemplateEngine()
        self.file_writer = FileWriter()


    def generate_entity(
        self,
        entity_name: str
    ):

        content = self.template_engine.render(
            template_folder="modules/templates/runtimes/dotnet",
            template_file="domain/entities/{entity}.cs.j2",
            context={
                "entity": entity_name,
                "namespace": "MyProject.Domain.Entities"
            }
        )

        self.file_writer.write(
            f"output/domain/entities/{entity_name}.cs",
            content
        )