# -*- coding: utf-8 -*-

msg = 10
bulding = {
    'soloma': {'max': 10, 'name': '🕸Солома:', 'time': str(round(int(msg) * 60 / 10)) + ' мин.'},
    'wood': {'max': 250, 'name': '🌴Дерево:', 'time': str(round(int(msg) * 180 / 250)) + ' мин.'},
    'stone': {'max': 500, 'name': '🪨Камень:', 'time': str(round(int(msg) * 300 / 500)) + ' мин.'},
    'metall': {'max': 1000, 'name': '🦾Металл:', 'time': str(round(int(msg) * 480 / 1000)) + ' мин.'},
    'mvk': {'max': 2000, 'name': '⚙МВК:', 'time': str(round(int(msg) * 720 / 2000)) + ' мин.'},
    'garage': {'max': 600, 'name': '🏗Гаражная дверь:', 'time': str(round(int(msg) * 480 / 600)) + ' мин.'},
    'metal_door': {'max': 250, 'name': '🚪Металлическая дверь:', 'time': str(round(int(msg) * 480 / 250)) + ' мин.'},
    'mvk_door': {'max': 1000, 'name': '🌫МВК дверь:', 'time': str(round(int(msg) * 720 / 1000)) + ' мин.'},
}


_text = ''
for k, v in bulding.items():
    if not int(msg) > v['max']:
        _text += v['name'].ljust(25) + '\t' + v['time'] + '\n'

print(_text)