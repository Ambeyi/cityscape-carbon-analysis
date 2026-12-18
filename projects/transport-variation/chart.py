"""Draw the shares of total squared variation."""
import csv
from pathlib import Path

root = Path(__file__).resolve().parent / 'results'
with (root/'components.csv').open() as stream:
    parts = {r['component']: r['share'] for r in csv.DictReader(stream)}
svg = ['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 206">',
       '<title>Share of total carbon footprint variation</title>',
       '<rect width="680" height="206" fill="#f5f8fa"/>',
       '<g font-family="sans-serif" fill="#18354b">',
       '<text x="24" y="34" font-size="21">Share of total variation</text>']
for i, (key, label, colour) in enumerate([
        ('within_ss', 'Within groups', '#006c68'),
        ('between_ss', 'Between groups', '#a44a20')]):
    y = 65 + 64*i
    svg.append(f'<text x="24" y="{y+20}" font-size="16">{label}</text>')
    svg.append(f'<rect x="171" y="{y}" width="400" height="28" fill="#dfe6eb"/>')
    value = parts[key]
    if value:
        svg.append(f'<rect x="171" y="{y}" width="{400*float(value)}" height="28" fill="{colour}"/>')
    number = f'{float(value):.2%}' if value else 'N/A'
    svg.append(f'<text x="650" y="{y+20}" text-anchor="end" font-size="17">{number}</text>')
svg.append('</g></svg>')
(root/'variation.svg').write_text(chr(10).join(svg), encoding='utf-8')
