import re


def calc_instructions(line):
    # only ?
    if re.match(r'^\?+$', line):
        return 1

    # only one barcode beside ?
    if re.match(r'^\?*[roygbv]\?*$', line):
        return 1

    return 0


def main(filename):
    with open(filename, 'r') as f:
        lines = f.read().splitlines()
    f.close()

    instructions = list(map(calc_instructions, lines))
    print(instructions)
    result = sum(instructions)

    return result


print('Part 1')
print('Sample result', main('sample.txt'))
# print('Main result', main('input.txt'))
