#!/usr/bin/env python3
"""Imprime los OA de un bloque: python3 scripts/oas.py MA03 [MA04 ...]"""
import json, sys
std = json.load(open('data/curriculum-standards.json'))
for code in sys.argv[1:]:
    for t in std['curricula'][0]['topics']:
        if t['key'].split(':')[1].startswith(code + '.'):
            print(f"{t['key'].split(':')[1][-2:]} [{t['data']['domain'][:14]}] {t['data']['description']}")
    print()
