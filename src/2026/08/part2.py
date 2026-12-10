def main(seed, start, length):
    current = seed
    step = 0

    while len(current) < start + length:
        step += 1
        current = current[1:] + current[0:step][::-1]

    return current[start:start + length]

offset = 100000000000000
print('Part 2')
# print('Sample result', main(seed='abcde', start=offset + 60, length=8))
print('Main result', main(seed='hqrnpjkg', start=offset + 1244, length=16))
