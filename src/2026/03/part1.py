def is_square(input, x, y, w):
    return input[x][y] == 1 and input[x][y + w] == 1 and input[x + w][y] == 1 and input[x + w][y + w] == 1


def main(filename):
    with open(filename, 'r') as f:
        lines = f.read().splitlines()
    f.close()
    input = [list(map(lambda x: 1 if x == '#' else 0, line)) for line in lines]

    result = 0
    for w in range(1, len(input)):
        for x in range(0, len(input) - w):
            for y in range(0, len(input[0]) - w):
                if is_square(input, x, y, w):
                    result += 1


    return result


print('Part 1')
print('Sample result', main('sample.txt'))
print('Main result', main('input.txt'))
