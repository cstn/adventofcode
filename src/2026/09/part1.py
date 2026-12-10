def print_board(board):
    for row in board:
        print(''.join(row))
    print('\n')


def tile(b, row, col):
    if row < 0 or col < 0:
        return '#'
    if row > len(b) - 1:
        return '#'
    if col > len(b[row]) - 1:
        return '#'
    return b[row][col]


def costs(b):
    result = 0
    for row in range(len(b)):
        for col in range(len(b[row])):
            if tile(b, row, col) == '|':
                microseconds = 2
            elif tile(b, row, col) == '-':
                microseconds = 3
            elif tile(b, row, col) == 'F':
                microseconds = 5
            elif tile(b, row, col) == '7':
                microseconds = 7
            elif tile(b, row, col) == 'L':
                microseconds = 11
            elif tile(b, row, col) == 'J':
                microseconds = 13
            else:
                microseconds = 0
            result += microseconds * (1 + row + col * 1000)

    return result


def main(filename):
    with open(filename, 'r') as f:
        lines = f.read().splitlines()
    f.close()
    b = [list(line) for line in lines]

    changed = True
    while changed:
        changed = False
        for row in range(len(b)):
            for col in range(len(b[row])):
                if tile(b, row, col) != '.':
                    continue
                if tile(b, row - 1, col) in ['#', 'L', 'J'] and tile(b, row, col - 1) in ['#', 'J', '7']:
                    b[row][col] = 'F'
                    changed = True
                elif tile(b, row - 1, col) in ['#', 'J', 'L'] and tile(b, row, col + 1) in ['#', 'F', 'L']:
                    b[row][col] = '7'
                    changed = True
                elif tile(b, row + 1, col) in ['#', 'F', '7'] and tile(b, row, col - 1) in ['#', 'J', '7']:
                    b[row][col] = 'L'
                    changed = True
                elif tile(b, row + 1, col) in ['#', '7', 'F'] and tile(b, row, col + 1) in ['#', 'L', 'F']:
                    b[row][col] = 'J'
                    changed = True
                elif tile(b, row - 1, col) in ['F', '7', '|'] and tile(b, row + 1, col) in ['J', 'L', '|']:
                    b[row][col] = '|'
                    changed = True
                elif tile(b, row, col - 1) in ['F', 'L', '-'] and tile(b, row, col + 1) in ['J', '7', '-']:
                    b[row][col] = '-'
                    changed = True

    return costs(b)


print('Part 1')
print('Sample result', main('sample.txt'))
print('Main result', main('input.txt'))
