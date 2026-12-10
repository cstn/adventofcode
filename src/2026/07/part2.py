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
        additional_lines = []
        for i, line in enumerate(lines):
            m1 = pattern1.match(line)
            m2 = pattern2.match(line)
            m3 = pattern3.match(line)

            if m1:
                name = m1.group(1)
                x = int(m1.group(2))
                y = int(m1.group(3))
                dict[name] = (x, y)
            elif m2:
                name = m2.group(1)
                x = int(m2.group(2))
                y = int(m2.group(3))
                relative = m2.group(4)
                if m2.group(4) in dict:
                    dict[name] = (dict[relative][0] + x, dict[relative][1] + y)
                    lines[i] = name + ' is at ' + str(dict[name][0]) + ',' + str(dict[name][1])
                else:
                    p21 = re.compile(rf"{name} is {x},{y} from ([A-Z]+)")
                    p22 = re.compile(rf"([A-Z]+) is {x},{y} from {name}")
                    for j, l in enumerate(lines):
                        if i == j:
                            continue
                        m21 = p21.match(l)
                        m22 = p22.match(l)
                        if m21:
                            additional_lines.append(f"{name} is {x},{y} from {m21.group(1)}")
                        elif m22:
                            additional_lines.append(f"{m22.group(1)} is {x},{y} from {relative}")
            elif m3 and m3.group(2) in dict and m3.group(3) in dict:
                name = m3.group(1)
                relative1 = m3.group(2)
                relative2 = m3.group(3)
                x = (dict[relative1][0] + dict[relative2][0]) // 2
                y = (dict[relative1][1] + dict[relative2][1]) // 2
                dict[name] = (x, y)
                lines[i] = name + ' is at ' + str(dict[name][0]) + ',' + str(dict[name][1])

        lines = lines + additional_lines

    found_shovel = dict['SHOVEL']
    found_x = dict['X']

    return f"{found_x[0]},{found_x[1]}"


print('Part 2')
print('Main result', main('input.txt'))
