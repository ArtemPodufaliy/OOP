from project.task_8_9.folder import Folder


def create_tree() -> Folder:
    root = Folder("root")
    root.add_file("a.txt", 10)
    root.add_folder("dir").add_file("b.txt", 20)

    return root


def test_total_size():
    assert create_tree().total_size() == 30


def test_count_files():
    assert create_tree().count_files() == 2


def test_find():
    tree = create_tree()

    assert tree.find("b.txt") == "root/dir/b.txt"
    assert tree.find("c.txt") is None
