from jinja2 import Environment, FileSystemLoader


class TemplateEngine:

    def render(
        self,
        template_folder: str,
        template_file: str,
        context: dict
    ) -> str:

        env = Environment(
            loader=FileSystemLoader(template_folder)
        )

        template = env.get_template(template_file)

        return template.render(**context)