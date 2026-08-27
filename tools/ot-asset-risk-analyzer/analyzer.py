import csv
from collections import Counter

RISK_BANDS = [(80, 'Critical'), (60, 'High'), (40, 'Medium'), (0, 'Low')]


def band(score):
    for threshold, label in RISK_BANDS:
        if score >= threshold:
            return label


def analyse(path):
    results = []
    with open(path, newline='', encoding='utf-8') as handle:
        for row in csv.DictReader(handle):
            criticality = int(row.get('criticality', 1))
            exposure = int(row.get('exposure', 1))
            lifecycle = int(row.get('lifecycle_risk', 1))
            score = round(((criticality * 0.5) + (exposure * 0.3) + (lifecycle * 0.2)) * 20, 1)
            results.append({**row, 'risk_score': score, 'risk_band': band(score)})
    return sorted(results, key=lambda item: item['risk_score'], reverse=True)


def summary(results):
    return Counter(item['risk_band'] for item in results)


if __name__ == '__main__':
    print('OT Asset Risk Analyzer — passive, offline analysis')
    print('Use approved CSV inventory data as input.')
