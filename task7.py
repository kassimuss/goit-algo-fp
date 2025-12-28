import random
import matplotlib.pyplot as plt


def simulate_2dice(n, seed=42):
    random.seed(seed)
    counts = {s: 0 for s in range(2, 13)}
    for _ in range(n):
        s = random.randint(1, 6) + random.randint(1, 6)
        counts[s] += 1
    probs = {s: counts[s] / n * 100 for s in counts}
    return counts, probs


def analytic_probs():
    base = {
        2: 1, 3: 2, 4: 3, 5: 4, 6: 5, 7: 6,
        8: 5, 9: 4, 10: 3, 11: 2, 12: 1
    }
    return {s: base[s] / 36 * 100 for s in base}


def main():
    n = 200000
    counts, probs = simulate_2dice(n)
    an = analytic_probs()

    print("Спроб:", n)
    print("Сума | МонтеКарло (%) | Аналітична (%) | АбсРізниця (%)")
    for s in range(2, 13):
        mc = probs[s]
        ap = an[s]
        print(f"{s:>4} | {mc:>13.4f} | {ap:>14.4f} | {abs(mc - ap):>16.4f}")

    xs = list(range(2, 13))
    ys_mc = [probs[x] for x in xs]
    ys_an = [an[x] for x in xs]

    plt.figure(figsize=(9, 5))
    plt.plot(xs, ys_mc, marker="o")
    plt.plot(xs, ys_an, marker="o")
    plt.title("Імовірності сум у відсотках (МонтеКарло vs Аналітична)")
    plt.xlabel("Сума")
    plt.ylabel("Імовірність (%)")
    plt.xticks(xs)
    plt.grid(True)
    plt.legend(["МонтеКарло", "Аналітична"])
    plt.show()


if __name__ == "__main__":
    main()
