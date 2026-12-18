#!/usr/bin/env python3
"""Validate inventory categories, canonical gateway references, and gateway evidence."""
import datetime
import json
import re
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
DOMAINS = {'hosting': 'running', 'ai_gateways': 'ai-gateways',
           'app_agents': 'agents', 'swe_agents': 'software-engineering'}


def check(condition, message):
    if not condition:
        raise ValueError(message)


def unique(values, context):
    check(len(values) == len(set(values)), f'{context}: duplicates')


def date(value):
    return datetime.date.fromisoformat(value)


def web_url(value):
    parsed = urlparse(value)
    return parsed.scheme == 'https' and bool(parsed.netloc)


def main():
    inventories = {domain: json.loads((ROOT / 'data' / f'{name}.json').read_text())
                   for domain, name in DOMAINS.items()}
    categories = {}
    gateways = inventories['ai_gateways']
    gateway_ids = [o['id'] for o in gateways['options']]
    unique(gateway_ids, 'gateway IDs')
    for domain, inventory in inventories.items():
        date(inventory['updated_at'])
        cats = [c['category'] for c in inventory['categories']]
        unique(cats, domain + ' categories')
        categories[domain] = set(cats)
        unique([o['name'] for o in inventory['options']], domain + ' names')
        for option in inventory['options']:
            check(option['category'] in cats, f'{option["name"]}: unknown category')
            for gateway_id in option.get('gateway_ids', []):
                check(gateway_id in gateway_ids, f'{option["name"]}: unknown gateway {gateway_id}')
    capability_ids = [c['id'] for c in gateways['capability_definitions']]
    unique(capability_ids, 'capability definitions')
    check(len(capability_ids) % 2 == 0, 'Comparison layout requires capability pairs')
    for option in gateways['options']:
        name = option['name']
        check(re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', option['id']), f'{name}: invalid stable ID')
        check(web_url(option['url']), f'{name}: invalid URL')
        check(option['status'] in {'active', 'preview', 'maintenance', 'transition'}, f'{name}: invalid status')
        check(option['license_model'] in {'open_core', 'commercial', 'managed_service'}, f'{name}: invalid license model')
        check(option['deployment_modes'] and set(option['deployment_modes']) <= {'managed', 'self_hosted', 'hybrid'}, f'{name}: invalid deployment')
        check(date(option['verified_at']) <= date(gateways['updated_at']), f'{name}: future review')
        check(option['sources'], f'{name}: missing sources')
        source_ids = [s['id'] for s in option['sources']]
        unique(source_ids, name + ' sources')
        for source in option['sources']:
            check(web_url(source['url']) and source['title'], f'{name}: invalid source')
            check(date(source['accessed_at']) <= date(option['verified_at']), f'{name}: source after review')
            if source.get('date'):
                # Sources can retain month-only publication precision.
                value = source['date'] + '-01' if len(source['date']) == 7 else source['date']
                check(date(value) <= date(option['verified_at']), f'{name}: future source')
        check(set(option['capabilities']) == set(capability_ids), f'{name}: missing or unknown capability')
        for key, value in option['capabilities'].items():
            check(value['status'] in {'available', 'preview', 'partial', 'not_documented'}, f'{name}/{key}: invalid status')
            check(value['notes'], f'{name}/{key}: scope required')
            check(set(value['source_ids']) <= set(source_ids), f'{name}/{key}: dangling source reference')
            if value['status'] != 'not_documented':
                check(value['source_ids'] and value['edition'], f'{name}/{key}: evidence and edition required')
    timeline = json.loads((ROOT / 'data/tools-timeline.json').read_text())
    unique([(m['name'], m['date']) for m in timeline['milestones']], 'timeline milestones')
    for milestone in timeline['milestones']:
        check(milestone['domain'] in categories, f'{milestone["name"]}: unknown domain')
        check(milestone['category'] in categories[milestone['domain']], f'{milestone["name"]}: unknown category')
        value = milestone['date']
        if len(value) == 4:
            value += '-01-01'
        elif len(value) == 7:
            value += '-01'
        check(date(value) <= date(timeline['updated_at']), f'{milestone["name"]}: future milestone')
    print(f'Validated {len(gateway_ids)} gateways, evidence, cross-links, all option categories, and {len(timeline["milestones"])} milestones.')


if __name__ == '__main__':
    main()
