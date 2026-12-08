def generate_password(current, start, length, step):
    if len(current) >= start + length:
        return current[start - 1:start - 1 + length]

    return generate_password(current + current[step - 1:step + step - 1][::-1], start, length, step + 1)


def main(seed, start, length):
    return generate_password(seed, start, length, 1)


print('Part 1')
print('Sample result', main(seed='abcde', start=60, length=8))
print('Main result', main(seed = 'hqrnpjkg', start = 1244, length = 16))
