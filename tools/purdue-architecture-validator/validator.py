import csv

LEVELS = {'Level 0': 0, 'Level 1': 1, 'Level 2': 2, 'Level 3': 3, 'DMZ': 3.5, 'Level 4': 4}


def review(path):
    findings = []
    with open(path, newline='', encoding='utf-8') as handle:
        for row in csv.DictReader(handle):
            src = LEVELS.get(row.get('source_zone'))
            dst = LEVELS.get(row.get('destination_zone'))
            if src is None or dst is None:
                findings.append((row, 'Unknown zone requires data review'))
            elif abs(src - dst) >= 3:
                findings.append((row, 'Long-distance zone path requires architecture review'))
    return findings


if __name__ == '__main__':
    print('Purdue Architecture Validator — offline review only')
