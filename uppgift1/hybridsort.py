import heapq

def heapsort(sequence):
    heapq.heapify_max(sequence)
    return [heapq.heappop_max(sequence) for _ in range(len(sequence))]

def median_of_three(sequence):
    first = sequence[0]
    middle = sequence[len(sequence) // 2]
    last = sequence[-1]
    return sorted([first, middle, last]) [1]

def hybrid_quicksort(sequence, depth=0, max_depth=10):
    if len(sequence) <= 1:
        return sequence
    
    if depth >= max_depth:
        return heapsort(sequence)
    
    pivot = median_of_three(sequence)

    smaller = [value for value in sequence if value < pivot]
    equal = [value for value in sequence if value == pivot]
    bigger = [value for value in sequence if value > pivot]

    return (
        hybrid_quicksort(smaller, depth + 1, max_depth) + equal + hybrid_quicksort(bigger, depth + 1, max_depth)
    )
