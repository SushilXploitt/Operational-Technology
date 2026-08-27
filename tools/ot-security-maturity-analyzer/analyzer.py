import csv


def analyse(path):
    rows = []
    with open(path, newline='', encoding='utf-8') as handle:
        for row in csv.DictReader(handle):
            score = float(row['score'])
            rows.append({'domain': row['domain'], 'score': score, 'gap': round(5 - score, 2)})
    average = round(sum(item['score'] for item in rows) / len(rows), 2) if rows else 0
    return {'overall_maturity': average, 'domains': sorted(rows, key=lambda item: item['score'])}


if __name__ == '__main__':
    print('OT Security Maturity Analyzer — assessment data analytics')
