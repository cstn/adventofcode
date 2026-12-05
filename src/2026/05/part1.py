import re

sample = '[9] [*9] [/2] [1->9] [oct] [bksp]'
input = '[*9] [bksp] [1->9] [9] [0->6] [*8] [2] [/3] [oct]'

def push_button(display, button):
    # [A]
    match = re.search(r'^\d$', button)
    if match:
        if display == '0':
            return int(match.group())
        else:
            return 10 * display + int(match.group())

    # [*A]
    match = re.search(r'^\*\d$', button)
    if match:
        return display * int(match.group()[1:])

    # [/A]
    match = re.search(r'^\/\d$', button)
    if match:
        return display // int(match.group()[1:])

    # [A->B]
    match = re.search(r'^\d->\d$', button)
    if match:
        return int(str(display).replace(match.group()[0], match.group()[3:]))

    # [oct]
    match = re.search(r'^oct$', button)
    if match:
        if display == 0:
            return 0
        else:
            return int(format(display, 'o'))

    # [bksp]
    match = re.search(r'^bksp$', button)
    if match:
        return display // 10

    return display


def generate_buttons(text):
    return text.replace(']', '').replace('[', '').split(' ')


def main(text, start):
    buttons = generate_buttons(text)
    result = [start]

    for i in buttons:
        display = start
        i_display = push_button(display, i)
        result.append(i_display)

        for j in buttons:
            j_display = push_button(i_display, j)
            result.append(j_display)

            for k in buttons:
                k_display = push_button(j_display, k)
                result.append(k_display)

    return sum(set(result))


print('Part 1')
print('Sample result', main(sample, start = 0))
print('Main result', main(input, start = 0))
