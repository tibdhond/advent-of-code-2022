from typing import Dict, TextIO, List

score_map: Dict[str, int] = {'X': 1, 'Y': 2, 'Z': 3, 'A': 4, 'B': 5, 'C': 6}
reverse_score_map: List[str] = ['X', 'Y', 'Z']
move_map: Dict[str, str] = {'X': 'Rock', 'Y': 'Paper', 'Z': 'Scissors', 'A': 'Rock', 'B': 'Paper', 'C': 'Scissors'}
result_map: Dict[str, int] = {'X': 0, 'Y': 3, 'Z': 6}
result_string_map: Dict[int, str] = {0: 'Loss', 3: 'Draw', 6: 'Win'}


def main():
    part1()
    part2()


def part1():
    total_score = 0
    with open("output_1.txt", "w+") as out:
        write_header(out)
        with open("input.txt", 'r') as f:
            for line in f:
                [opp_move, your_move] = line.strip().split(" ")

                [win_score, shape_score] = calc_score1(opp_move, your_move)
                score: int = win_score + shape_score
                total_score += score

                out.write(
                    f"{format_string(move_map[opp_move], 0)}{format_string(move_map[your_move], 1)}"
                    f"{format_string(result_string_map[win_score], 1)}{format_string(str(score), 1)}"
                    f"{format_string(str(total_score), 2)}\n"
                )

            print(f"Part1: {total_score}")


def part2():
    total_score = 0
    with open("output_2.txt", "w+") as out:
        write_header(out)
        with open("input.txt", 'r') as f:
            for line in f:
                [opp_move, result] = line.strip().split(" ")

                [win_score, shape_score] = calc_score2(opp_move, result)
                score: int = win_score + shape_score
                total_score += score

                out.write(
                    f"{format_string(move_map[opp_move], 0)}"
                    f"{format_string(move_map[reverse_score_map[shape_score-1]], 1)}"
                    f"{format_string(result_string_map[win_score], 1)}{format_string(str(score), 1)}"
                    f"{format_string(str(total_score), 2)}\n"
                )

            print(f"Part2: {total_score}")


def calc_score1(opp_move: str, your_move: str) -> [int, int]:
    global score_map

    shape_score: int = score_map[your_move]

    # shift by 1 so loss = 0, draw = 1, win = 2
    win_score: int = ((shape_score - score_map[opp_move] + 1) % 3) * 3

    return [win_score, shape_score]


def calc_score2(opp_move: str, result: str) -> [int, int]:
    global score_map

    win_score: int = result_map[result]
    shape_score: int = (score_map[opp_move] - 2 + win_score//3) % 3 + 1

    return [win_score, shape_score]


def write_header(target: TextIO):
    target.write(
        f"{format_string('Opp move', 0)}{format_string('Your move', 1)}"
        f"{format_string('Result', 1)}{format_string('Score', 1)}{format_string('Cumulative score', 2)}\n"
    )
    target.write(''.join('-' for _ in range(5 * 19 + 1)))
    target.write('\n')


def format_string(message: str, pos: int) -> str:
    max_length: int = 18
    diff: int = max_length - len(message)
    is_odd: bool = diff % 2 == 1
    spaces = "".join([' ' for _ in range(diff // 2)])

    return f"|{spaces}{message}{spaces}{' ' if is_odd else ''}{'|' if pos > 1 else ''}"


if __name__ == '__main__':
    main()
