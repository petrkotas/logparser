
import re
from collections import Counter, defaultdict

LOG_FILE = '../data/ocp/ARO.7255068686984152404.catalog-operator-679c4bf55-67lz2.current.log'

def parse_log_line(line):
    # Remove timestamp at the start
    line = line.strip()
    m = re.match(r'^(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}\.\d+Z)\s+(.*)$', line)
    if not m:
        return None, None
    timestamp, rest = m.groups()
    # Find all key=value or key="value with spaces", allowing dots in key
    pattern = r'([\w\.-]+)=((?:"[^"]*")|(?:[^\s]+))'
    matches = re.findall(pattern, rest)
    # Build a pattern string: key1=TYPE key2=TYPE ...
    pattern_parts = []
    for k, v in matches:
        if v.startswith('"') and v.endswith('"'):
            vtype = 'STR'
        elif v.isdigit():
            vtype = 'INT'
        else:
            vtype = 'VAL'
        pattern_parts.append(f'{k}={vtype}')
    pattern_str = ' '.join(pattern_parts)
    return pattern_str, matches

def main():
    pattern_counter = Counter()
    with open(LOG_FILE, 'r', encoding='utf-8') as f:
        for line in f:
            pattern_str, _ = parse_log_line(line)
            if pattern_str:
                pattern_counter[pattern_str] += 1

    print(f"{'Pattern':<80} | {'Count':<5}")
    print('-'*90)
    for pattern, count in pattern_counter.most_common():
        print(f"{pattern:<80} | {count:<5}")

if __name__ == '__main__':
    main()
