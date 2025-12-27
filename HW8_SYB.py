# Обʼєднааня кабелів - щоб мінімізувати загальні витрати, щоразу зʼєднуємо два найкоротших
# кабелі. Беремо 2 мінімальні довжини з купи, платимо їх суму, назад у купу кладемо новий кабель із довжиною "сума"
# повторюємо, поки не лишиться 1 кабель
import heapq
from typing import List, Tuple


def min_cable_connection_cost(lengths: List[int]) -> Tuple[int, List[Tuple[int, int, int]]]:
    """
    Повертає:
      - мінімальні загальні витрати
      - список кроків з'єднання у форматі (a, b, a+b)
    """
    if not lengths:
        return 0, []

    if any(x < 0 for x in lengths):
        raise ValueError("Довжини кабелів мають бути невід’ємними числами.")

    heap = lengths[:]          # копія
    heapq.heapify(heap)        # мін-купа
    total_cost = 0
    steps: List[Tuple[int, int, int]] = []

    while len(heap) > 1:
        a = heapq.heappop(heap)
        b = heapq.heappop(heap)
        s = a + b
        total_cost += s
        steps.append((a, b, s))
        heapq.heappush(heap, s)

    return total_cost, steps


if __name__ == "__main__":
    cables = [8, 4, 6, 12]
    cost, steps = min_cable_connection_cost(cables)

    print("Кабелі:", cables)
    print("Кроки з'єднання (a, b -> a+b):")
    for a, b, s in steps:
        print(f"  {a} + {b} -> {s}")
    print("Мінімальні загальні витрати:", cost)
