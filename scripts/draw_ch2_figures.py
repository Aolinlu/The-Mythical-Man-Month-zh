"""Regenerate the eight SVGs in chapter 2: python scripts/draw_ch2_figures.py"""

from html import escape
from pathlib import Path


FIGURES = Path(__file__).resolve().parents[1] / 'docs' / 'figures'
FONT = 'system-ui, Microsoft YaHei, PingFang SC, Noto Sans CJK SC, sans-serif'
INK = '#17273b'
MUTED = '#475569'
AXIS = '#526074'
BLUE = '#1d5674'
RUST = '#94431e'


def text(x, y, label, *, size=20, color=INK, anchor='start', weight=400):
    return (
        f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
        f'text-anchor="{anchor}" font-weight="{weight}">{escape(label)}</text>'
    )


def path(d, color, *, width=2, dash=None):
    pattern = f' stroke-dasharray="{dash}"' if dash else ''
    return (
        f'<path d="{d}" fill="none" stroke="{color}" '
        f'stroke-width="{width}" stroke-linecap="round"{pattern}/>'
    )


def save(number, title, description, elements, height):
    content = '\n  '.join(elements)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="660" height="{height}" viewBox="0 0 660 {height}" role="img" aria-labelledby="title description">
  <title id="title">{escape(title)}</title>
  <desc id="description">{escape(description)}</desc>
  <rect width="660" height="{height}" rx="16" fill="white"/>
  <g font-family="{FONT}">
  {content}
  </g>
</svg>
'''
    (FIGURES / f'fg2-{number}.svg').write_text(svg, encoding='utf-8', newline='\n')


def draw_trends():
    # The original curves have no numeric scale. These paths show their shapes.
    ideal = 'M118 68 C127 150 230 214 598 237'
    trends = (
        ('任务完全可以并行', '工期随人数增加而缩短', ideal, (330, 161)),
        ('任务不能并行', '加人不改变工期', 'M118 138 H598', (310, 117)),
        ('任务可并行，但需要沟通', '加人有用，省下的时间越来越少',
         'M118 68 C148 157 282 179 598 190', (301, 151)),
        ('各部分关系复杂', '沟通开销超过并行收益',
         'M118 97 C180 155 242 184 321 182 S510 133 598 82', (380, 209)),
    )
    for number, (title, label, curve, label_position) in enumerate(trends, start=1):
        elements = [
            text(66, 39, '工期（月）', weight=600),
            text(638, 277, '人数（人）', anchor='end', weight=600),
            path('M80 62 V251 H620 M75 69 L80 62 L85 69 M613 246 L620 251 L613 256', AXIS),
            *(path(f'M80 {y} H87', AXIS, width=1) for y in range(94, 251, 39)),
            *(path(f'M{x} 244 V251', AXIS, width=1) for x in range(121, 611, 68)),
        ]
        if number == 3:
            elements.extend((
                path(ideal, MUTED, width=1.8, dash='6 7'),
                text(358, 210, '不需要沟通的理想情况', size=17, color=MUTED),
            ))
        elements.extend((
            path(curve, BLUE, width=3.5),
            text(*label_position, label, size=19, color=BLUE, weight=650),
            text(80, 277, '示意图 · 无数值刻度', size=16, color=MUTED),
        ))
        save(number, title, f'横轴是人数，纵轴是工期。{label}。', elements, 294)


def month(value):
    return round(64 + 68 * value, 1)


def people(value):
    return 255 - 34 * value


def schedule_axes(show_deadline):
    elements = [
        text(64, 38, '人数（人）', weight=600),
        text(634, 306, '时间（月）', anchor='end', weight=600),
    ]
    for n in range(1, 6):
        y = people(n)
        elements.append(path(f'M64 {y} H608', '#dae2e9', width=1))
        elements.append(text(52, y + 6, str(n), size=18, color=MUTED, anchor='end'))
    if show_deadline:
        deadline = month(4)
        elements.extend((
            path(f'M{deadline} 77 V255', RUST, width=1.75, dash='5 6'),
            text(deadline, 65, '原定交付', size=17, color=RUST, anchor='middle'),
        ))
    elements.append(path('M64 77 V255 H608', AXIS))
    for n in range(9):
        x = month(n)
        elements.append(path(f'M{x} 255 V261', AXIS, width=1.5))
        elements.append(text(x, 282, str(n), size=18, color=MUTED, anchor='middle'))
    return elements


def draw_schedules():
    schedules = (
        ('原计划', (1, 2, 3, 4), ('3 人 × 4 个月', '计划投入 12 人月')),
        ('仅第一段被低估', (2, 3, 4, 5), ('剩余 9 人月', '维持 3 人，延迟 1 个月')),
        ('各段都被低估', (2, 4, 6, 8), ('剩余 18 人月', '维持 3 人，延迟 4 个月')),
        # B sits just beyond month 3 in the original schematic, without an exact date.
        ('加两人后的进度', (2, 3.3, 4, 5), ('培训后有 5 人', '剩余超过 7 人月')),
    )
    for number, (title, milestones, notes) in enumerate(schedules, start=5):
        elements = schedule_axes(number != 5)
        three = people(3)
        five = people(5)
        if number == 5:
            elements.append(path(f'M64 {three} H{month(4)}', BLUE, width=3.5))
        else:
            elements.append(f'<rect x="64" y="{three - 8}" width="136" height="16" rx="2" fill="#e3eff6" stroke="{BLUE}" stroke-width="2"/>')
            elements.append(text(82, three + 37, '已用 2 个月', size=17, color=BLUE))
            if number == 8:
                elements.extend((
                    path(f'M{month(2)} {three} V{five} H{month(3)}', BLUE, width=2.5, dash='6 6'),
                    path(f'M{month(3)} {five} H{month(5)}', BLUE, width=3.5),
                    text(month(2) + 10, 133, '第 3 个月培训', size=18, color=BLUE),
                    text(month(2) + 10, 155, '月底结束', size=17, color=MUTED),
                ))
            else:
                elements.append(path(f'M{month(2)} {three} H{month(milestones[-1])}', BLUE, width=3.5))

        for letter, point in zip('ABCD', milestones):
            y = five if number == 8 and letter != 'A' else three
            x = month(point)
            elements.extend((
                f'<circle cx="{x}" cy="{y}" r="4.5" fill="{BLUE}"/>',
                text(x, y + 28, letter, size=19, color=BLUE, anchor='middle', weight=700),
            ))
        elements.extend((
            text(369, 212, notes[0], size=21, color=INK, weight=650),
            text(369, 237, notes[1], size=18, color=MUTED),
        ))
        save(number, title, f'横轴是时间，纵轴是人数。{notes[0]}。{notes[1]}。', elements, 326)


if __name__ == '__main__':
    draw_trends()
    draw_schedules()
