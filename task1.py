import heapq


def min_cost_to_connect_cables(cables):
    # If there is nothing or only one cable, cost is zero
    if not cables or len(cables) == 1:
        return 0

    heap = list(cables)
    heapq.heapify(heap)

    total_cost = 0

    # Always connect two smallest cables
    while len(heap) > 1:
        first = heapq.heappop(heap)
        second = heapq.heappop(heap)

        merged = first + second
        total_cost += merged

        heapq.heappush(heap, merged)

    return total_cost


def main():
    line = input('Enter cable lengths separated by space (or press Enter for example): ').strip()
    if line:
        data = list(map(int, line.split()))
        print(min_cost_to_connect_cables(data))
        return

    example = [4, 3, 5, 2, 6]
    print('Input:', example)
    print('Minimum cost:', min_cost_to_connect_cables(example))


if __name__ == '__main__':
    main()
