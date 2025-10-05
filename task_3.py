import heapq

if __name__ == '__main__':
    cables_lengths = [5, 1, 3, 2, 1]
    heapq.heapify(cables_lengths)

    step_sum = 0
    while cables_lengths:
        next_cable = heapq.heappop(cables_lengths)
        print(f"Current step sum: {step_sum}, cable length: {next_cable}")
        step_sum += next_cable


    print(f"Step sum: {step_sum}")
