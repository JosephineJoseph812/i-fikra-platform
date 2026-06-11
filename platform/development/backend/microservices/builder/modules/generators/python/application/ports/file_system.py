from abc import ABC, abstractmethod


class FileSystem(ABC):

    @abstractmethod
    def write_file(
        self,
        path: str,
        content: str
    ):
        pass