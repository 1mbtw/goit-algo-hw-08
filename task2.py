import heapq


def merge_k_lists(lists):
    # Merge k sorted lists using a min-heap
    min_heap = []

    for i, lst in enumerate(lists):
        if lst:
            heapq.heappush(min_heap, (lst[0], i, 0))

    merged = []

    while min_heap:
        value, list_idx, element_idx = heapq.heappop(min_heap)
        merged.append(value)

        next_idx = element_idx + 1
        if next_idx < len(lists[list_idx]):
            next_value = lists[list_idx][next_idx]
            heapq.heappush(min_heap, (next_value, list_idx, next_idx))

    return merged


def main():
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    merged_list = merge_k_lists(lists)
    print('Sorted list:', merged_list)


if __name__ == '__main__':
    main()
