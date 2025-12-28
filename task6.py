def greedy_algorithm(items, budget):
    ratio = []
    for name, v in items.items():
        ratio.append((v["calories"] / v["cost"], name))
    ratio.sort(reverse=True)

    chosen = []
    cost_sum = 0
    cal_sum = 0
    for _, name in ratio:
        c = items[name]["cost"]
        if cost_sum + c <= budget:
            chosen.append(name)
            cost_sum += c
            cal_sum += items[name]["calories"]
    return chosen, cost_sum, cal_sum


def dynamic_programming(items, budget):
    names = list(items.keys())
    n = len(names)
    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        name = names[i - 1]
        cost = items[name]["cost"]
        cal = items[name]["calories"]
        for b in range(budget + 1):
            dp[i][b] = dp[i - 1][b]
            if cost <= b:
                dp[i][b] = max(dp[i][b], dp[i - 1][b - cost] + cal)

    chosen = []
    b = budget
    for i in range(n, 0, -1):
        if dp[i][b] != dp[i - 1][b]:
            name = names[i - 1]
            chosen.append(name)
            b -= items[name]["cost"]
    chosen.reverse()

    cost_sum = sum(items[x]["cost"] for x in chosen)
    cal_sum = sum(items[x]["calories"] for x in chosen)
    return chosen, cost_sum, cal_sum


def main():
    items = {
        "pizza": {"cost": 50, "calories": 300},
        "hamburger": {"cost": 40, "calories": 250},
        "hot-dog": {"cost": 30, "calories": 200},
        "pepsi": {"cost": 10, "calories": 100},
        "cola": {"cost": 15, "calories": 220},
        "potato": {"cost": 25, "calories": 350},
    }

    budget = 100

    g_items, g_cost, g_cal = greedy_algorithm(items, budget)
    d_items, d_cost, d_cal = dynamic_programming(items, budget)

    print("Бюджет:", budget)
    print("Жадібний алгоритм:", g_items, "вартість=", g_cost, "калорії=", g_cal)
    print("Динамічне програмування:", d_items, "вартість=", d_cost, "калорії=", d_cal)


if __name__ == "__main__":
    main()
