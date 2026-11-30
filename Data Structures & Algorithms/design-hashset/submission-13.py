class AVL:
    def __init__(self, value):
        self.value = value
        self.height = 1
        self.left = None
        self.right = None

    @staticmethod
    def get_inorder_successor_value(root: "AVL") -> int:
        current_node = root
        while current_node.left is not None:
            current_node = current_node.left
        return current_node.value

    @staticmethod
    def height(root) -> int:
        if not root:
            return 0
        else:
            return root.height

    @staticmethod
    def balance_factor(root) -> int:
        if not root:
            return 0
        else:
            return AVL.height(root.left) - AVL.height(root.right)

    @staticmethod
    def rotate_left(root) -> "AVL":
        # Save reference to the right child and the left subchild
        right_child = root.right
        left_child_of_right_child = right_child.left

        # Do the reassignment
        root.right = left_child_of_right_child
        right_child.left = root

        # Update the heights of the rotated children
        # NOTE: Update the child height first (root is now the child here)
        root.height = 1 + max(AVL.height(root.left), AVL.height(root.right))
        right_child.height = 1 + max(AVL.height(right_child.left), AVL.height(right_child.right))

        # The right child is the new Root
        return right_child

    @staticmethod
    def rotate_right(root) -> "AVL":
        # Save reference to the necessary nodes
        left_child = root.left
        right_child_of_left_child = left_child.right

        # Do the reassignment
        root.left = right_child_of_left_child
        left_child.right = root

        # Recompute the heights
        root.height = 1 + max(AVL.height(root.left), AVL.height(root.right))
        left_child.height = 1 + max(AVL.height(left_child.left), AVL.height(left_child.right))

        # The left child is now the new Root
        return left_child

    @staticmethod
    def insert(root: "AVL", key: int) -> "AVL":
        # Create a new root if the current root value is None
        if not root:
            return AVL(key)

        # Recursively insert the key into the left or right subtree based on its value
        if key < root.value:
            root.left = AVL.insert(root.left, key)
        elif key > root.value:
            root.right = AVL.insert(root.right, key)

        # Rebalance the AVL Tree and return the root
        return AVL.rebalance(root)

    @staticmethod
    def delete(root: "AVL", key: int) -> "AVL":
        if not root:
            return root

        if key < root.value:
            # The node to delete is on the left
            root.left = AVL.delete(root.left, key)
        elif key > root.value:
            # The node to delete is on the right
            root.right = AVL.delete(root.right, key)
        else:
            # Continue to the left or right until we find a fork
            # with two Leaves
            if root.left is None:
                return root.right
            elif root.right is None:
                return root.left

            # Find the next in-order successor
            successor = AVL.get_inorder_successor_value(root.right)

            # Copy in the successor value then delete it from the right subtree
            root.value = successor
            root.right = AVL.delete(root.right, successor)

        return AVL.rebalance(root)

    @staticmethod
    def rebalance(root: "AVL") -> "AVL":
        # Update the height of the current node
        root.height = 1 + max(AVL.height(root.left), AVL.height(root.right))

        # Get the balance factors of the root, right and left child
        root_balance_factor = AVL.balance_factor(root)
        left_child_balance_factor = AVL.balance_factor(root.left)
        right_child_balance_factor = AVL.balance_factor(root.right)

        is_left_heavy = root_balance_factor > 1
        is_right_heavy = root_balance_factor < -1

        # Note: a child with balance 0 must always get one single rotation, or
        # else it will result in imbalance, hence is R child L heavy is mirrored
        is_left_child_left_heavy = left_child_balance_factor >= 0
        is_left_child_right_heavy = left_child_balance_factor < 0
        is_right_child_left_heavy = right_child_balance_factor > 0    # not >=
        is_right_child_right_heavy = right_child_balance_factor <= 0  # not <

        if is_left_heavy and is_left_child_left_heavy:
            # Left-left rotation
            return AVL.rotate_right(root)
        elif is_right_heavy and is_right_child_right_heavy:
            # Right-right rotation
            return AVL.rotate_left(root)
        elif is_left_heavy and is_left_child_right_heavy:
            # Left-right rotation
            root.left = AVL.rotate_left(root.left)
            return AVL.rotate_right(root)
        elif is_right_heavy and is_right_child_left_heavy:
            # Right-left rotation
            root.right = AVL.rotate_right(root.right)
            return AVL.rotate_left(root)

        # No imbalance
        return root

    @staticmethod
    def find(root: "AVL", key: int) -> bool:
        if not root:
            return False
        elif root.value == key:
            return True
        elif key < root.value:
            return AVL.find(root.left, key)
        elif key > root.value:
            return AVL.find(root.right, key)
        return False


class MyHashSet:
    def __init__(self):
        self.bucket_size = 11
        self.buckets = [None for i in range(self.bucket_size)]
    
    def hash(self, key: int) -> int:
        return key % self.bucket_size

    def add(self, key: int) -> None:
        if not self.contains(key):
            self.buckets[self.hash(key)] = AVL.insert(self.buckets[self.hash(key)], key)

    def remove(self, key: int) -> None:
        if self.contains(key):
            self.buckets[self.hash(key)] = AVL.delete(self.buckets[self.hash(key)], key)

    def contains(self, key: int) -> bool:
        return AVL.find(self.buckets[self.hash(key)], key)

# Your MyHashSet object will be instantiated and called as such:
# obj = MyHashSet()
# obj.add(key)
# obj.remove(key)
# param_3 = obj.contains(key)