import numpy as np
import re


def main(filename):
    with open(filename, 'r') as f:
        lines = f.read().splitlines()
    f.close()

    pattern0 = re.compile(r"SHOVEL is at (\d+)\,(\d+)")
    pattern1 = re.compile(r"([A-Z]+) is at (\d+)\,(\d+)")
    pattern2 = re.compile(r"([A-Z]+) is ([\+\-]\d+)\,([\+\-]\d+) from ([A-Z]+)")
    pattern3 = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")

    dict = {}
    while not any(pattern0.match(l) for l in lines):
        for i, line in enumerate(lines):
            m1 = pattern1.match(line)
            m2 = pattern2.match(line)
            m3 = pattern3.match(line)

            if m1:
                name = m1.group(1)
                x = int(m1.group(2))
                y = int(m1.group(3))
                dict[name] = (x, y)
            elif m2 and m2.group(4) in dict:
                name = m2.group(1)
                x = int(m2.group(2))
                y = int(m2.group(3))
                relative = m2.group(4)
                dict[name] = (dict[relative][0] + x, dict[relative][1] + y)
                lines[i] = name + ' is at ' + str(dict[name][0]) + ',' + str(dict[name][1])
            elif m3 and m3.group(2) in dict and m3.group(3) in dict:
                name = m3.group(1)
                relative1 = m3.group(2)
                relative2 = m3.group(3)
                x = (dict[relative1][0] + dict[relative2][0]) // 2
                y = (dict[relative1][1] + dict[relative2][1]) // 2
                dict[name] = (x, y)
                lines[i] = name + ' is at ' + str(dict[name][0]) + ',' + str(dict[name][1])

    found = dict['SHOVEL']

    return f"{found[0]},{found[1]}"


print('Part 1')
print('Sample result', main('sample.txt'))
print('Main result', main('input.txt'))
