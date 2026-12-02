"""Reproduz os 15 gráficos da versão 35 da monografia a partir dos dados agregados.

Executar: python gerar_graficos.py
As imagens originais extraídas do Word ficam preservadas numa pasta separada.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
import textwrap

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.ticker import MaxNLocator

ROOT = Path(__file__).resolve().parent
BLUE = '#2F6690'
RED = '#B4452F'
INK = '#1A1A1A'

def percentage(value: int, base: int) -> Decimal:
    """Arredondamento decimal convencional, incluindo 2/32 -> 6,3%."""
    return (Decimal(value) * 100 / Decimal(base)).quantize(Decimal('0.1'), rounding=ROUND_HALF_UP)

def decimal_label(value, digits=0):
    return f'{value:.{digits}f}'.replace('.', ',')

def validate(graphs):
    expected = [str(i).zfill(2) for i in range(2, 16)] + ['D1']
    if [g['figure'] for g in graphs] != expected:
        raise ValueError('São esperadas as Figuras 2 a 15 e D1, nessa ordem.')
    for graph in graphs:
        if len(graph['labels']) != len(graph['values']) or any(v < 0 for v in graph['values']):
            raise ValueError('Categorias ou valores inválidos: ' + graph['figure'])
        if not graph['kind'].endswith('mean') and not graph.get('multiple_response') and sum(graph['values']) != graph['base']:
            raise ValueError('Total diferente da base de cálculo: ' + graph['figure'])
        if graph['kind'].endswith('mean') and any(not 1 <= v <= 5 for v in graph['values']):
            raise ValueError('Média fora da escala 1 a 5.')

def draw(graph, output):
    horizontal = graph['kind'].startswith('horizontal')
    percent = graph['kind'].endswith('percent')
    mean = graph['kind'].endswith('mean')
    count = graph['values']
    values = [float(percentage(v, graph['base'])) for v in count] if percent else count
    labels = graph.get('display_labels', graph['labels'])
    wrap_width = 39 if horizontal else 15
    labels = ['\n'.join(textwrap.wrap(label, wrap_width, break_long_words=False)) if '\n' not in label else label for label in labels]
    colors = graph.get('colors', [RED if i in graph.get('highlights', []) else BLUE for i in range(len(values))])
    height_cm = max(5.6, 0.88 * len(labels) + 2.8) if horizontal else 8.5
    fig, ax = plt.subplots(figsize=(15.5 / 2.54, height_cm / 2.54))
    positions = list(range(len(values)))
    if horizontal:
        ax.barh(positions, values, color=colors, height=0.62, zorder=3)
        ax.set_yticks(positions, labels)
        ax.invert_yaxis()
        ax.set_xlabel(graph.get('axis_label', 'Percentagem de respondentes (%)' if percent else 'n.º de estudantes'), color=INK)
        ax.xaxis.grid(True, color='#D9D9D9', linewidth=0.7, zorder=0)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        ax.spines['left'].set_visible(False)
        limit = 100 if percent else 5 if mean else max(values) * 1.12
        ax.set_xlim(0, limit)
        if not percent and not mean: ax.xaxis.set_major_locator(MaxNLocator(integer=True))
        for i, value in enumerate(values):
            label = f'{decimal_label(percentage(count[i], graph["base"]), 1)}% (n = {count[i]})' if percent else decimal_label(value, 2 if mean else 0)
            ax.text(value + limit * 0.012, i, label, ha='left', va='center', fontsize=8.4, color=INK, clip_on=False)
    else:
        ax.bar(positions, values, color=colors, width=0.64, zorder=3)
        ax.set_xticks(positions, labels)
        ax.set_ylabel(graph.get('axis_label', 'Percentagem de respondentes (%)' if percent else 'n.º de estudantes'), color=INK)
        ax.yaxis.grid(True, color='#D9D9D9', linewidth=0.7, zorder=0)
        ax.spines['top'].set_visible(False)
        ax.spines['right'].set_visible(False)
        upper = max(values) * (1.24 if percent else 1.13)
        ax.set_ylim(0, upper)
        if not percent: ax.yaxis.set_major_locator(MaxNLocator(integer=True))
        for i, value in enumerate(values):
            if percent:
                label = decimal_label(percentage(count[i], graph['base']), 1)
                if graph.get('include_count', True): label += f'%\n(n = {count[i]})'
            else: label = decimal_label(value)
            ax.text(i, value + upper * 0.015, label, ha='center', va='bottom', fontsize=8.5, color=INK)
    ax.set_axisbelow(True)
    fig.tight_layout(pad=0.7)
    target = output / graph['file']
    fig.savefig(target, dpi=300, bbox_inches='tight', facecolor='white', metadata={'Title': graph['caption'], 'Description': 'Reprodução a partir dos dados agregados da monografia, versão 35.'})
    plt.close(fig)
    return target

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, default=ROOT / 'imagens-geradas-python')
    args = parser.parse_args()
    dataset = json.loads((ROOT / 'dados-graficos.json').read_text(encoding='utf8'))
    graphs = dataset['graphs']
    validate(graphs)
    args.output_dir.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({'font.family': 'DejaVu Serif', 'font.size': 9, 'axes.edgecolor': '#444444', 'axes.linewidth': 0.8, 'figure.dpi': 150, 'savefig.dpi': 300})
    manifest = []
    for graph in graphs:
        target = draw(graph, args.output_dir)
        manifest.append({'figura': graph['figure'], 'ficheiro': target.name, 'sha256': hashlib.sha256(target.read_bytes()).hexdigest()})
        print(target)
    with (args.output_dir / 'manifesto-geracao.csv').open('w', encoding='utf8', newline='') as file:
        writer = csv.DictWriter(file, fieldnames=['figura', 'ficheiro', 'sha256'])
        writer.writeheader(); writer.writerows(manifest)

if __name__ == '__main__':
    main()
