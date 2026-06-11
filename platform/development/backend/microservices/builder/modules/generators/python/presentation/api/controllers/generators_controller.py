class GeneratorsController:

    def __init__(
        self,
        handler
    ):
        self.handler = handler

    def generate(
        self,
        request
    ):
        return self.handler.handle(
            request
        )