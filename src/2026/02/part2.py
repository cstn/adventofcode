waypoints = 'roygbv'

def main(filename):
    with open(filename, 'r') as f:
        line = f.read().strip()
    f.close()
    input = list(line)

    result = 0
    position = 0

    while (len(input) > 0):
        max_steps = 0
        next_waypoint = ''
        next_position = position

        for w in set(input):
            pos = waypoints.find(w, position + 1) if waypoints.find(w, position + 1) != -1 else waypoints.find(w, 0, position + 1)
            steps = pos - position if pos > position else pos - position + len(waypoints)
            if steps > max_steps:
                next_waypoint = w
                max_steps = steps
                next_position = pos

        position = next_position
        result += max_steps
        input.remove(next_waypoint)

    return result


print('Part 2')
print('Sample result', main('sample.txt'))
print('Main result', main('input.txt'))
