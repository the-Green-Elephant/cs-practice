import sys

from stats import average_by_city, read_valid, warmest_city


if __name__ == '__main__':
    lines = sys.stdin.read().splitlines()
    records = read_valid(lines)
    invalid_count = sum(bool(line.strip()) for line in lines) - len(records)
    averages = average_by_city(records)
    city = warmest_city(records)

    print(len(records))
    print(invalid_count)
    print(f'{averages[city]:.1f}' if city else '0.0')
