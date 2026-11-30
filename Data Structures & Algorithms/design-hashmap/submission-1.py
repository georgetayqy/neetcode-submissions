class AVL:
    def __init__(self, key: int, value: int):
        self.key = key
        self.value = value
        self.height = 1
        self.left = None
        self.right = None

    @staticmethod
    def get_inorder_successor_value(root: "AVL") -> int:
        current_node = root
        while current_node.left is not None:
            current_node = current_node.left
        return current_node.key

    @staticmethod
    def height(root) -> int:
        """
        Returns the height of the given node. Leaves are at height 0.

        @param root: The node for which to calculate the height.
        @return: The height of the node. If the node is None, returns 0.
        """

        if not root:
            return 0
        else:
            return root.height

    @staticmethod
    def balance_factor(root) -> int:
        """
        Returns the balance factor of the given node.
        Balance Factor = height(left subtree) - height(right subtree)

        @param root: The node for which to calculate the balance factor.
        @return: The balance factor of the node. If -ve, the node is right-heavy.
                 If +ve, the node is left-heavy. If 0, the node is balanced.
        """

        if not root:
            return 0
        else:
            return AVL.height(root.left) - AVL.height(root.right)

    @staticmethod
    def rotate_left(root) -> "AVL":
        """
        Does a left rotation on the selected node.

        For left rotations, we need the target node, the right child of the target node,
        and the left child of the right child of the target node.

        We then need to recompute the height.

        @param root: The node to a left rotation on
        @return the new Root
        """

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
        """
        Does a right rotation on the selected node.

        For right rotation, we need the target node, the left child of the target node,
        and the right child of the left child of the target node.

        We then need to recompute the height.

        @param The node to do a right rotation on
        @return the new Root
        """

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
    def insert(root: "AVL", key: int, value: int) -> "AVL":
        """
        Inserts a value into the AVL Tree

        @param root: AVL Tree root to insert a value into
        @param key: Item to insert into root, must be comparable
        """

        # Create a new root if the current root value is None
        if not root:
            return AVL(key, value)

        # Recursively insert the key into the left or right subtree based on its value
        if key < root.key:
            root.left = AVL.insert(root.left, key, value)
        elif key > root.key:
            root.right = AVL.insert(root.right, key, value)

        # Rebalance the AVL Tree and return the root
        return AVL.rebalance(root)

    @staticmethod
    def delete(root: "AVL", key: int) -> "AVL":
        """
        Deletes the key from the AVL Tree

        @param root: AVL Tree root to delete a value from
        @param key: Item to delete from root
        @return the new Root
        """

        if not root:
            return root

        if key < root.key:
            # The node to delete is on the left
            root.left = AVL.delete(root.left, key)
        elif key > root.key:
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
            root.key = successor
            root.right = AVL.delete(root.right, successor)

        return AVL.rebalance(root)

    @staticmethod
    def rebalance(root: "AVL") -> "AVL":
        """
        Does the AVL Rebalancing (Rotations).

        @param root: AVL Node to rebalance
        @return the new Root
        """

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
    def find(root: "AVL", key: int) -> Optional["AVL"]:
        """
        Finds the key in the AVL Tree.

        @param root: The tree to look for the key
        @param key: The value to look for
        @return True if found else False
        """

        if not root:
            return None
        elif root.key == key:
            return root
        elif key < root.key:
            return AVL.find(root.left, key)
        elif key > root.key:
            return AVL.find(root.right, key)
        return None

    @staticmethod
    def inorder_traversal(root: "AVL", output: list) -> None:
        """
        Inorder traversal of the AVL Tree.

        @param root: The tree to traverse
        @param output: The output list
        """

        if not root:
            return

        AVL.inorder_traversal(root.left, output)
        output.append(root.value)
        AVL.inorder_traversal(root.right, output)


class MyHashMap:
    def __init__(self):
        self.bucket_size = 11
        self.buckets = [None for i in range(self.bucket_size)]
    
    def hash(self, key: int) -> int:
        return key % self.bucket_size

    def put(self, key: int, value: int) -> None:
        bucket = self.buckets[self.hash(key)]
        if (root := AVL.find(bucket, key)) is not None:
            root.value = value
        else:
            self.buckets[self.hash(key)] = AVL.insert(
                self.buckets[self.hash(key)],
                key, value
            )

    def get(self, key: int) -> int:
        bucket = self.buckets[self.hash(key)]
        if (root := AVL.find(bucket, key)) is not None:
            return root.value
        else:
            return -1

    def remove(self, key: int) -> None:
        if self.get(key) == -1:
            return
        
        self.buckets[self.hash(key)] = AVL.delete(
            self.buckets[self.hash(key)],
            key
        )



# Your MyHashMap object will be instantiated and called as such:
# obj = MyHashMap()
# obj.put(key,value)
# param_2 = obj.get(key)
# obj.remove(key)