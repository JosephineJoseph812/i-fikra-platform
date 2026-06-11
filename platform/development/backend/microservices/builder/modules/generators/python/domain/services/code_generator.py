from abc import ABC, abstractmethod


class CodeGenerator(ABC):

    @abstractmethod
    async def generate(
        self,
        runtime: str,
        microservice_name: str
    ) -> None:
        pass