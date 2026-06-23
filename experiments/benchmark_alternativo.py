import random
import time
from matplotlib.pylab import size
import matplotlib.pyplot as plt
import statistics

from sorting.quick_sort import quick_sort

def insertion_sort(mylist):
    n = len(mylist)
    for i in range(1, n):
        insert_index = i
        current_value = mylist.pop(i)

        for j in range(i - 1, -1, -1):
            if mylist[j] > current_value:
                insert_index = j

        mylist.insert(insert_index, current_value)

def measure(func, arr):
    start = time.perf_counter()
    func(arr)
    end = time.perf_counter()
    return (end - start) * 1000


sizes = [100, 500, 1000, 2500, 5000, 7500, 10000]
repeats = 5

quick_times = []
insert_times = []

for n in sizes:
    q_times = []
    i_times = []

    for _ in range(repeats):
        base = [random.randint(0, 10000) for _ in range(n)]

        q_times.append(measure(lambda x: quick_sort(x), base.copy()))
        i_times.append(measure(insertion_sort, base.copy()))

    quick_times.append(statistics.mean(q_times))
    insert_times.append(statistics.mean(i_times))


plt.plot(sizes, quick_times, marker='o', label="Quick Sort")
plt.plot(sizes, insert_times, marker='o', label="Insertion Sort")

plt.xlabel("Tamanho da entrada")
plt.ylabel("Tempo (ms)")
plt.title("Quick Sort vs Insertion Sort")
plt.legend()
plt.grid(True)

plt.savefig(f"./results/plot_ins_compare.png", dpi=300, bbox_inches='tight')

plt.show()