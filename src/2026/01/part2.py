def main(filename, reverse=True):
    with open(filename, 'r') as f:
        lines = f.read().splitlines()
    f.close()
    input = [int(line) for line in lines]

    dict = {}
    for i in range(len(input)):
        dict[input[i]] = dict[input[i]] + 1 if input[i] in dict else 1

    inversed_dict = [(value, key) for key, value in dict.items()]
    sorted_inversed_dict = sorted(inversed_dict, reverse=reverse)

    result = 1
    for i in range(3):
        result *= sorted_inversed_dict[i][1]

    return result


print('Part 1')
print('Sample result', main('sample.txt', False))
print('Main result', main('input.txt', False))
