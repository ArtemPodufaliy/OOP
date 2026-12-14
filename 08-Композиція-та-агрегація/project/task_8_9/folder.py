from project.task_8_9.file import File


class Folder:
    """Folder creates and owns files and folders (composition)."""

    def __init__(self, name: str):
        self._name = name
        self._children = []

    @property
    def name(self) -> str:
        return self._name

    def add_file(self, name: str, size: int) -> File:
        file = File(name, size)
        self._children.append(file)

        return file

    def add_folder(self, name: str) -> "Folder":
        folder = Folder(name)
        self._children.append(folder)

        return folder

    def total_size(self) -> int:
        return sum(child.total_size() for child in self._children)

    def count_files(self) -> int:
        return sum(child.count_files() for child in self._children)

    def find(self, name: str) -> str | None:
        """Return path to the file or None."""
        for child in self._children:
            path = child.find(name)

            if path is not None:
                return f"{self.name}/{path}"

        return None
