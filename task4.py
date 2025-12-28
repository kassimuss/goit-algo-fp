import uuid
import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="#87CEEB"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0.0, y=0.0, layer=1):
    if node is None:
        return graph
    graph.add_node(node.id, color=node.color, label=str(node.val))
    if node.left:
        graph.add_edge(node.id, node.left.id)
        lx = x - 1 / (2 ** layer)
        pos[node.left.id] = (lx, y - 1)
        add_edges(graph, node.left, pos, x=lx, y=y - 1, layer=layer + 1)
    if node.right:
        graph.add_edge(node.id, node.right.id)
        rx = x + 1 / (2 ** layer)
        pos[node.right.id] = (rx, y - 1)
        add_edges(graph, node.right, pos, x=rx, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root, title_text=""):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    add_edges(tree, tree_root, pos)
    colors = [node[1]["color"] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]["label"] for node in tree.nodes(data=True)}
    plt.figure(figsize=(9, 6))
    if title_text:
        plt.title(title_text)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()


def heapify(arr):
    a = arr[:]
    n = len(a)

    def sift_down(i):
        while True:
            l = 2 * i + 1
            r = 2 * i + 2
            m = i
            if l < n and a[l] < a[m]:
                m = l
            if r < n and a[r] < a[m]:
                m = r
            if m == i:
                break
            a[i], a[m] = a[m], a[i]
            i = m

    for i in range(n // 2 - 1, -1, -1):
        sift_down(i)
    return a


def build_tree_from_heap(heap_arr):
    nodes = [Node(v) for v in heap_arr]
    for i in range(len(nodes)):
        li = 2 * i + 1
        ri = 2 * i + 2
        if li < len(nodes):
            nodes[i].left = nodes[li]
        if ri < len(nodes):
            nodes[i].right = nodes[ri]
    return nodes[0] if nodes else None


def main():
    masyv = [10, 3, 5, 1, 7, 9, 2, 8, 6, 4]
    kupa = heapify(masyv)
    root = build_tree_from_heap(kupa)
    print("Масив:", masyv)
    print("Бінарна купа:", kupa)
    if root:
        draw_tree(root, "Візуалізація бінарної купи")


if __name__ == "__main__":
    main()
