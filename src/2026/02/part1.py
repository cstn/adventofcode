waypoints = 'roygbv'

def main(filename):
    with open(filename, 'r') as f:
        input = f.read().strip()
    f.close()

    result = 0
    position = 0
    for c in list(input):
        next_pos = waypoints.find(c, position + 1)
        if next_pos == -1:
            next_pos = waypoints.find(c)
            steps = next_pos + len(waypoints) - position
        else:
            steps = next_pos - position
        result += steps
        position = next_pos
    return result


print('Part 1')
print('Sample result', main('sample.txt'))
print('Main result', main('input.txt'))
