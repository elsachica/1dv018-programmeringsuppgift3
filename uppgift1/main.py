from hybridsort import hybrid_quicksort
import random
import time
import matplotlib.pyplot as plt

def experiment():
    list_sizes = [10000, 40000, 90000, 120000, 150000]
    depths = [2, 4, 8, 16, 32]

    results = {}

    for depth in depths:
        times = []
        for list_size in list_sizes:
            sequence = random.sample(range(list_size * 2), list_size)
            start_time = time.time()
            hybrid_quicksort(sequence, max_depth=depth)
            end_time = time.time()
            times.append(end_time - start_time)
            print(f"Liststorlek={list_size}, Djup={depth}, Tid={end_time - start_time:.5f}s")
        results[depth] = times

    for depth, times in results.items():
        plt.plot(list_sizes, times, marker='o', label=f'Djup={depth}')

    plt.xlabel('Liststorlek')
    plt.ylabel('Tid (sekunder)')
    plt.title('Hybridsort – jämförelse mellan olika djup')
    plt.legend()
    plt.grid(True)
    plt.show()

if __name__ == "__main__":
    experiment()
