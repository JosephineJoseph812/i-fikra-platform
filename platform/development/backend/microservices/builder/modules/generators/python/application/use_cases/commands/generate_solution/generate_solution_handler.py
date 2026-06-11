class GenerateSolutionHandler:

    def __init__(
        self,
        architecture_repository,
        generator_factory
    ):
        self.architecture_repository = architecture_repository
        self.generator_factory = generator_factory

    def handle(
        self,
        command
    ):

        architecture = (
            self.architecture_repository
            .get_by_id(command.architecture_id)
        )

        generator = (
            self.generator_factory
            .create(command.runtime)
        )

        generator.generate(
            architecture,
            command.output_path
        )