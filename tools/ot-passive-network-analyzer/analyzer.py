import csv
from collections import Counter


def load_flows(path):
    with open(path, newline='', encoding='utf-8') as handle:
        return list(csv.DictReader(handle))


def analyse(flows):
    protocols = Counter(flow.get('protocol', 'unknown') for flow in flows)
    crossings = []
    for flow in flows:
        src_zone = flow.get('source_zone', '').strip()
        dst_zone = flow.get('destination_zone', '').strip()
        if src_zone and dst_zone and src_zone != dst_zone:
            crossings.append(flow)
    return {
        'total_flows': len(flows),
        'protocols': dict(protocols),
        'cross_zone_flows': len(crossings),
        'review_items': crossings,
    }


if __name__ == '__main__':
    print('OT Passive Network Communication Analyzer')
    print('Offline analysis only. Use authorized exported metadata.')
