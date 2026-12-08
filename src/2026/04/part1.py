from itertools import batched


def chunk_string(a, size, fill='?'):
    return [a[i:i + size].ljust(size, fill) for i in range(0, len(a), size)]


def compare_strings(str):
    for i in range(len(str[0])):
        symbols = set([c[i] for c in str])
        if len(symbols) == 1:
            continue
        if len(symbols) > 2:
            return False
        if not '?' in symbols:
            return False
    return True


def find_chunk(line):
    for i in range(1, len(line) + 1):
        c = [chunk for chunk in chunk_string(line, i)]
        if len(c) > 1:
            if compare_strings(c):
                return c
    return [line]


def main(filename):
    with open(filename, 'r') as f:
        lines = f.read().splitlines()
    f.close()

    result = 0

    for line in lines:
        best = find_chunk(line)
        result += len(best[0])

    return result


print('Part 1')
print('Test result', main('test.txt'))
print('Sample result', main('sample.txt'))
print('Main result', main('input.txt'))
