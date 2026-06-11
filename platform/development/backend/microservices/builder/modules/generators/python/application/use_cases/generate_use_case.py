from development.backend.microservices.builder.modules.generation.python.infrastructure.generators.default_code_generator import DefaultCodeGenerator


class GenerateUseCase:

    def __init__(self):
        self.generator = DefaultCodeGenerator()

    async def execute(self, runtime: str, microservice_name: str):
        await self.generator.generate(runtime, microservice_name)