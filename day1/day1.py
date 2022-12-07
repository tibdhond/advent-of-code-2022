from typing import List


class Elf:
    def __init__(self):
        self.items = []
        self.total = 0

    def add_item(self, calories: int):
        self.items.append(calories)
        self.total += calories

    def __str__(self):
        items: str = ", ".join([f"{item}" for item in self.items])
        return f"(Items: {items}, Total: {self.total})"

    def __repr__(self):
        return self.__str__()


def main():
    current_elf: Elf = Elf()
    best_elves: List[Elf] = [current_elf]
    with open("input.txt", 'r') as f:
        for line in f:
            if line == '\n':
                add_to_elves_list(best_elves, current_elf)
                current_elf = Elf()
            else:
                current_elf.add_item(int(line))

        print(best_elves)
        print(sum([elf.total for elf in best_elves]))


def add_to_elves_list(elf_list: List[Elf], elf: Elf):
    i: int = len(elf_list)
    while i > 0 and elf.total > elf_list[i-1].total:
        i -= 1

    elf_list.insert(i, elf)
    if len(elf_list) > 3:
        elf_list.pop()


if __name__ == '__main__':
    main()
