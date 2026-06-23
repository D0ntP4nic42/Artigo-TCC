import random

def quick_sort(arr):
    arr = arr.copy()

    random.shuffle(arr)

    _quick_sort(arr, 0, len(arr) - 1)
    return arr


def _quick_sort(arr, lo, hi):
    if lo >= hi:
        return

    p = partition(arr, lo, hi)

    _quick_sort(arr, lo, p - 1)
    _quick_sort(arr, p + 1, hi)


def partition(arr, lo, hi):
    pivot = arr[lo]

    i = lo + 1
    j = hi

    while True:

        while i <= hi and arr[i] < pivot:
            i += 1

        while j >= lo and arr[j] > pivot:
            j -= 1

        if i >= j:
            break

        arr[i], arr[j] = arr[j], arr[i]
        i += 1
        j -= 1

    arr[lo], arr[j] = arr[j], arr[lo]

    return j