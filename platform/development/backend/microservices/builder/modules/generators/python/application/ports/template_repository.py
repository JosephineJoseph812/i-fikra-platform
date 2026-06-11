from abc import ABC, abstractmethod


class TemplateRepository(ABC):

    @abstractmethod
    def get_template(
        self,
        runtime: str,
        template_path: str
    ) -> str:
        pass