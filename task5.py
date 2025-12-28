import uuid
from collections import deque
import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="#48FF3E"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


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


def add_edges(graph, node, pos, x=0.0, y=0.0, layer=1):
    if node is None:
        return
    graph.add_node(node.id, color=node.color, label=str(node.val))
    if node.left:
        graph.add_edge(node.id, node.left.id)
        lx = x - 1 / (2 ** layer)
        pos[node.left.id] = (lx, y - 1)
        add_edges(graph, node.left, pos, lx, y - 1, layer + 1)
    if node.right:
        graph.add_edge(node.id, node.right.id)
        rx = x + 1 / (2 ** layer)
        pos[node.right.id] = (rx, y - 1)
        add_edges(graph, node.right, pos, rx, y - 1, layer + 1)


def draw_tree(root, title_text):
    graph = nx.DiGraph()
    pos = {root.id: (0, 0)}
    add_edges(graph, root, pos)
    colors = [n[1]["color"] for n in graph.nodes(data=True)]
    labels = {n[0]: n[1]["label"] for n in graph.nodes(data=True)}
    plt.figure(figsize=(9, 6))
    plt.title(title_text)
    nx.draw(graph, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()


def hex_gradient(n, start="#48FF3E", end="#DCFFDA"):
    s = start.lstrip("#")
    e = end.lstrip("#")
    sr, sg, sb = int(s[0:2], 16), int(s[2:4], 16), int(s[4:6], 16)
    er, eg, eb = int(e[0:2], 16), int(e[2:4], 16), int(e[4:6], 16)
    res = []
    for i in range(n):
        t = i / (n - 1) if n > 1 else 0
        r = round(sr + (er - sr) * t)
        g = round(sg + (eg - sg) * t)
        b = round(sb + (eb - sb) * t)
        res.append(f"#{r:02X}{g:02X}{b:02X}")
    return res


def dfs(root):
    order = []
    stack = [root]
    while stack:
        node = stack.pop()
        order.append(node)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return order


def bfs(root):
    order = []
    queue = deque([root])
    while queue:
        node = queue.popleft()
        order.append(node)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return order


def apply_colors(root, order, title_text):
    colors = hex_gradient(len(order))
    for i, node in enumerate(order):
        node.color = colors[i]
    draw_tree(root, title_text)


def main():
    masyv = [10, 3, 5, 1, 7, 9, 2, 8, 6, 4]
    kupa = heapify(masyv)
    root = build_tree_from_heap(kupa)

    apply_colors(root, dfs(root), "DFS обхід бінарної купи")
    apply_colors(root, bfs(root), "BFS обхід бінарної купи")


if __name__ == "__main__":
    main()
