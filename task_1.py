from avl_tree import insert, min_value_node

if __name__ == '__main__':
    # Driver program to test the above functions
    root = None
    keys = [10, 20, 30, 25, 28, 27, -1, 25, 26, 31, 24]

    for key in keys:
        root = insert(root, key)
        print("Вставлено:", key)
        print("AVL-Дерево:")
        print(root)

    print("Найменше значення в дереві:", min_value_node(root))

