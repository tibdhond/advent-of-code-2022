from typing import List


def main():
    part1()
    part2()


def part1():
    with open("input.txt", 'r') as f:
        total: int = 0
        for line in f:
            common: str = find_common(line.strip())
            if common:
                prio: int = get_prio(common)
                print(f"Common: {common}: {prio}")
                total += prio
        print(f"Total part 1: {total}")


def part2():
    with open("input.txt", 'r') as f:
        total: int = 0
        group = []
        for line in f:
            group.append(line.strip())

            if len(group) == 3:
                common: str = find_common2(group)
                if common:
                    prio: int = get_prio(common)
                    print(f"Common: {common}: {prio}")
                    total += prio

                group = []
        print(f"Total part 2: {total}")


def find_common(sack: str) -> str:
    occurrences: List[int] = [0 for _ in range(52)]
    middle: int = len(sack) // 2
    i: int = 0

    while i < middle:
        prio: int = get_prio(sack[i])-1
        if occurrences[prio] == 0:
            occurrences[prio] += 1

        i += 1

    while i < len(sack):
        prio: int = get_prio(sack[i])-1
        if occurrences[prio] != 0:
            return sack[i]

        i += 1


def find_common2(group: List[str]):
    occurrences: List[int] = [0 for _ in range(52)]
    for i, sack in enumerate(group):
        j: int = 0

        while j < len(sack):
            prio: int = get_prio(sack[j])-1
            if occurrences[prio] == i:
                occurrences[prio] += 1
            if occurrences[prio] == len(group):
                return sack[j]

            j += 1

def get_prio(item: str) -> int:
    ascii_number: int = ord(item)
    return ascii_number - 38 if ascii_number < 97 else ascii_number - 96


if __name__ == '__main__':
    main()
