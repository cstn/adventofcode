import numpy as np
import re


def main(filename):
    with open(filename, 'r') as f:
        lines = f.read().splitlines()
    f.close()
    input = [re.split(r',|\-', line) for line in lines]
    size = max([int(x) for line in input for x in line]) + 1

    matrix = np.zeros((size , size))
    for i in range(len(input)):
        source = int(input[i][0])
        targets = [int(n) for n in input[i][1:]]
        for target in targets:
            for j in range(len(matrix[source])):
                if matrix[source, j] != 0:
                    matrix[source, j] += 1
            for j in range(len(matrix[source])):
                if matrix[j, source] != 0:
                    matrix[j, source] += 1
            matrix[source, target] += 1
            matrix[target, source] += 1

    # fix me
    row_sums = np.sum(matrix, axis=1)
    max_index = np.argmax(row_sums)

    return max_index


print('Part 1')
print('Sample result', main('sample.txt'))
print('Main result', main('input.txt'))
