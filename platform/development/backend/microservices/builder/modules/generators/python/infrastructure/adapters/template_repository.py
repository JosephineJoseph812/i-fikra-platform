from pathlib import Path


class TemplateRepository:

    def __init__(self):
        self.base_path = Path(__file__).resolve().parents[4] / "core" / "templates"

    def get_template(self, template_path: str) -> str:
        full_path = self.base_path / template_path

        if not full_path.exists():
            raise FileNotFoundError(f"Template not found: {full_path}")

        return full_path.read_text()