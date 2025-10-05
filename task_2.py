from avl_tree import insert

def tree_sum(root):
    if root is None:
        return 0
    return root.key + tree_sum(root.left) + tree_sum(root.right)


if __name__ == '__main__':
    # Driver program to test the above functions
    root = None
    keys = [10, 20, 30, 25, 28, 27, -1, 25, 26, 31, 24]

    for key in keys:
        root = insert(root, key)

    total = tree_sum(root)
    print(f"Tree sum calculation: {total}")
    print(f"Check with sum(), ignoring duplicates: {sum(set(keys))}")

