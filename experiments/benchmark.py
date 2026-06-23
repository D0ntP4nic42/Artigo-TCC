import random
import time
import statistics
import matplotlib.pyplot as plt
import pandas as pd

from sorting.bubble_sort import bubble_sort
from sorting.insertion_sort import insertion_sort
from sorting.quick_sort import quick_sort

SIZES = [100, 500, 1000, 2500, 5000, 7500, 10000]
REPEATS = 5

def generate_data(size, case="random"):
    if case == "random":
        return [random.randint(0, 10000) for _ in range(size)]
    elif case == "sorted":
        return list(range(size))
    elif case == "reversed":
        return list(range(size, 0, -1))
    
def measure(sort_function, data):
    start = time.perf_counter()
    sort_function(data)
    end = time.perf_counter()

    return (end - start) * 1000


def run_benchmark(case="random"):
    results = {
        "bubble": {"mean": [], "std": []},
        "insertion": {"mean": [], "std": []},
        "quick": {"mean": [], "std": []},
    }

    for size in SIZES:
        bubble_times = []
        insertion_times = []
        quick_times = []

        for _ in range(REPEATS):
            base_data = generate_data(size, case)

            bubble_times.append(measure(bubble_sort, base_data))
            insertion_times.append(measure(insertion_sort, base_data))
            quick_times.append(measure(quick_sort, base_data))

        results["bubble"]["mean"].append(statistics.mean(bubble_times))
        results["bubble"]["std"].append(statistics.stdev(bubble_times))

        results["insertion"]["mean"].append(statistics.mean(insertion_times))
        results["insertion"]["std"].append(statistics.stdev(insertion_times))

        results["quick"]["mean"].append(statistics.mean(quick_times))
        results["quick"]["std"].append(statistics.stdev(quick_times))

    return results

def plot_results(results, case_name):
    plt.figure(figsize=(8, 5))

    plt.errorbar(SIZES, results["bubble"]["mean"],
                 yerr=results["bubble"]["std"],
                 label="Bubble Sort", marker='o')

    plt.errorbar(SIZES, results["insertion"]["mean"],
                 yerr=results["insertion"]["std"],
                 label="Insertion Sort", marker='o')

    plt.errorbar(SIZES, results["quick"]["mean"],
                 yerr=results["quick"]["std"],
                 label="Quick Sort", marker='o')

    plt.xlabel("Tamanho da entrada")
    plt.ylabel("Tempo (ms)")
    plt.title(f"Benchmark de Algoritmos ({case_name})")
    plt.legend()
    plt.grid(True)

    plt.savefig(f"./results/plot_{case_name}.png", dpi=300, bbox_inches='tight')

    plt.show()

def print_df(results, case_name):
    df = pd.DataFrame({
        "Tamanho": SIZES,
        "Bubble Sort (ms)": results["bubble"]["mean"],
        "Insertion Sort (ms)": results["insertion"]["mean"],
        "Quick Sort (ms)": results["quick"]["mean"]
    })

    print(f"\nResultados do Benchmark ({case_name}):")
    print(df)

def save_latex_table(results, case_name):
    df = pd.DataFrame({
        "Tamanho": SIZES,
        "Bubble Sort (ms)": results["bubble"]["mean"],
        "Insertion Sort (ms)": results["insertion"]["mean"],
        "Quick Sort (ms)": results["quick"]["mean"]
    })

    latex_table = df.to_latex(index=False, float_format="%.3f")

    with open(f"./results/results_{case_name}.tex", "w", encoding="utf-8") as f:
        f.write(latex_table)

if __name__ == "__main__":
    for case in ["random", "sorted", "reversed"]:
        print(f"\nExecutando caso: {case}")
        results = run_benchmark(case)
        plot_results(results, case)
        print_df(results, case)
        save_latex_table(results, case)