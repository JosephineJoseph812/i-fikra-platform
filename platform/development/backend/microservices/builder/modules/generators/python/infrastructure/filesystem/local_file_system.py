from pathlib import Path


class LocalFileSystem:

    def write_file(
        self,
        path: str,
        content: str
    ):

        Path(path).parent.mkdir(
            parents=True,
            exist_ok=True
        )

        Path(path).write_text(content)