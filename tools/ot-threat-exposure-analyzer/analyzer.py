def exposure_score(asset):
    criticality = float(asset.get('criticality', 1))
    exposure = float(asset.get('exposure', 1))
    lifecycle = float(asset.get('lifecycle_risk', 1))
    controls = float(asset.get('control_coverage', 5))
    return round((criticality * 0.35 + exposure * 0.30 + lifecycle * 0.20 + (5-controls) * 0.15) * 20, 1)


def prioritise(assets):
    results = []
    for asset in assets:
        score = exposure_score(asset)
        results.append({**asset, 'exposure_score': score})
    return sorted(results, key=lambda item: item['exposure_score'], reverse=True)


if __name__ == '__main__':
    print('OT Threat Exposure Analyzer — offline assessment analytics')
