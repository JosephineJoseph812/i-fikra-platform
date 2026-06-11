from jinja2 import Template


class JinjaRenderer:

    def render(self, template_content: str, context: dict) -> str:
        template = Template(template_content)
        return template.render(**context)