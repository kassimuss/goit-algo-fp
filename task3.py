import heapq


def dijkstra(graf, start):
    dist = {v: float("inf") for v in graf}
    dist[start] = 0
    kupа = [(0, start)]

    while kupа:
        current_dist, v = heapq.heappop(kupа)
        if current_dist > dist[v]:
            continue
        for to, weight in graf[v]:
            new_dist = current_dist + weight
            if new_dist < dist[to]:
                dist[to] = new_dist
                heapq.heappush(kupа, (new_dist, to))
    return dist


def main():
    graf = {
        "A": [("B", 4), ("C", 2)],
        "B": [("A", 4), ("C", 5), ("D", 10)],
        "C": [("A", 2), ("B", 5), ("D", 3)],
        "D": [("B", 10), ("C", 3)]
    }

    start = "A"
    result = dijkstra(graf, start)

    print("Найкоротші шляхи від вершини", start)
    for v in sorted(result):
        print(v, "->", result[v])


if __name__ == "__main__":
    main()
