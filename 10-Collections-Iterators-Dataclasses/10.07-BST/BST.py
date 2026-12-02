
class Node:
    """Окремий вузол бінарного дерева."""

    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None


class BinarySearchTree:
    """Бінарне дерево для зберігання чисел."""

    def __init__(self):
        self.root = None

    def add(self, value):
        # Додаємо нове значення до дерева
        if self.root is None:
            self.root = Node(value)
            return

        current = self.root

        while True:
            if value < current.value:
                if current.left is None:
                    current.left = Node(value)
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = Node(value)
                    return
                current = current.right

    def contains(self, value):
        # Шукаємо значення в дереві
        current = self.root

        while current is not None:
            if current.value == value:
                return True
            if value < current.value:
                current = current.left
            else:
                current = current.right

        return False

    def inorder(self):
        # Повертаємо значення у відсортованому порядку
        result = []

        def visit(node):
            if node is not None:
                visit(node.left)
                result.append(node.value)
                visit(node.right)

        visit(self.root)
        return result

    def height(self):
        # Визначаємо висоту дерева
        def get_height(node):
            if node is None:
                return 0

            return 1 + max(
                get_height(node.left),
                get_height(node.right)
            )

        return get_height(self.root)

