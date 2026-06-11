from pathlib import Path


class FileWriter:

    def write(
        self,
        path: str,
        content: str
    ):

        Path(path).parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(path, "w") as file:
            file.write(content)