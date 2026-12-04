def count_square(input, x, y, w):
    result = 0
    for i in range(w):
        # top left / top right / bottom left / bottom right
        if input[x + i][y] == 1 and input[x + w][y + i] == 1 and input[x][y + w - i] == 1 and input[x + w - i][y + w] == 1:
            result += 1

    return result


def main(filename):
    with open(filename, 'r') as f:
        lines = f.read().splitlines()
    f.close()
    input = [list(map(lambda x: 1 if x == '#' else 0, line)) for line in lines]

    result = 0
    for w in range(1, len(input)):
        for x in range(0, len(input) - w):
            for y in range(0, len(input[0]) - w):
                result += count_square(input, x, y, w)

    return result


print('Part 2')
print('Sample result', main('sample2.txt'))
print('Main result', main('input.txt'))
