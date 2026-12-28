"""Regenerate chapter 12's figures: python scripts/draw_ch12_figures.py."""

from pathlib import Path


FIGURES = Path(__file__).resolve().parents[1] / 'docs' / 'figures'


def save(number, title, description, height, content):
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="660" height="{height}" viewBox="0 0 660 {height}" role="img" aria-labelledby="title description">
  <title id="title">{title}</title>
  <desc id="description">{description}</desc>
  <rect width="660" height="{height}" rx="16" fill="white"/>
  <g font-family="system-ui, Microsoft YaHei, PingFang SC, sans-serif" fill="#17273b">
    {content}
  </g>
</svg>
'''
    (FIGURES / f'fg12-{number}.svg').write_text(svg, encoding='utf-8', newline='\r\n')


def draw_usage():
    # PDF page 144 has monthly ticks but no numbers on the vertical axis.
    # January 1965 and the start of 1966 are the seventh and nineteenth ticks.
    ticks = ' '.join(f'M{80 + 27 * month} 285 v-{13 if month in (7, 19) else 6}'
                     for month in range(21))
    save(1, '目标机机时用量的增长',
         '横轴标出 1965 年 1 月和 1966 年初，纵轴是 Model 40 每月使用的小时数，没有数值刻度。曲线先缓升，随后陡增，最后趋平。',
         340, f'''<path d="M80 54 V285 H620 {ticks}" fill="none" stroke="#526074" stroke-width="1.5"/>
    <path d="M80 271 C143 270 235 263 282 258 C327 253 325 208 348 163 C375 114 484 102 620 102" fill="none" stroke="#1d5674" stroke-width="3.5" stroke-linecap="round"/>
    <text x="80" y="34" font-size="20" font-weight="600">Model 40 每月机时（小时）</text>
    <g fill="#475569" font-size="17" text-anchor="middle">
      <text x="269" y="315">1965 年 1 月</text>
      <text x="593" y="315">1966 年初</text>
    </g>''')


def draw_productivity():
    # Transcribed from the printed table on PDF page 150.
    rows = (
        ('程序', '规模', '编程方式', '指令数/人年'),
        ('ESS 主程序', '800,000', '批处理（B）', '500–1000'),
        ('7094 ESS 支持程序', '120,000', '批处理（B）', '2100–3400'),
        ('360 ESS 支持程序', '32,000', '交互式（C）', '8000'),
        ('360 ESS 支持程序', '8,300', '批处理（B）', '4000'),
    )
    elements = ['<rect x="16" y="14" width="628" height="42" rx="9" fill="#e3eff6"/>']
    for index, row in enumerate(rows):
        y = 42 + 39 * index
        weight = 600 if index == 0 else 400
        elements.append(f'<g font-size="17" font-weight="{weight}">')
        for label, x, anchor in zip(row, (32, 299, 412, 555), ('start', 'middle', 'middle', 'middle')):
            elements.append(f'  <text x="{x}" y="{y}" text-anchor="{anchor}">{label}</text>')
        elements.append('</g>')
        if 0 < index < len(rows) - 1:
            elements.append(f'<path d="M16 {y + 13} H644" stroke="#dae2e9"/>')
    save(2, '批处理与交互式编程的生产率对比',
         '表中列出 ESS 主程序和三项支持程序的规模、编程方式及每人年的指令数。360 支持程序的交互式与批处理记录分别为每人年 8000 和 4000 条指令。',
         220, '\n    '.join(elements))


if __name__ == '__main__':
    draw_usage()
    draw_productivity()
