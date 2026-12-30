"""Regenerate chapter 8's four figures: python scripts/draw_ch8_figures.py.

The scatter points and curves are traced from PDF pages 103 and 106.
The coordinates below are positions on the scans, not numerical source data.
Figure 8.2 is transcribed from PDF page 105.
"""

from html import escape
from pathlib import Path


FIGURES = Path(__file__).resolve().parents[1] / 'docs' / 'figures'
INK = '#17273b'
MUTED = '#475569'
AXIS = '#526074'
GRID = '#dae2e9'
BLUE = '#1d5674'
RUST = '#94431e'
WIDTH = 672


def text(x, y, label, *, anchor='start', size=16, color=INK, weight=400):
    return (
        f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
        f'fill="{color}" font-weight="{weight}">{escape(label)}</text>'
    )


def path(commands, color, width=1, dash=''):
    pattern = f' stroke-dasharray="{dash}"' if dash else ''
    return (
        f'<path d="{commands}" fill="none" stroke="{color}" '
        f'stroke-width="{width}" stroke-linejoin="round" stroke-linecap="round"{pattern}/>'
    )


def dot(x, y, color):
    return f'<circle cx="{x}" cy="{y}" r="3.6" fill="{color}"/>'


def save(number, title, description, elements, height):
    content = '\n    '.join(elements)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}" role="img" aria-labelledby="title description">
  <title id="title">{escape(title)}</title>
  <desc id="description">{escape(description)}</desc>
  <rect width="{WIDTH}" height="{height}" rx="16" fill="white"/>
  <g font-family="system-ui, Microsoft YaHei, PingFang SC, sans-serif">
    {content}
  </g>
</svg>
'''
    (FIGURES / f'fg8-{number}.svg').write_text(svg, encoding='utf-8', newline='\r\n')


def axes(x_labels, y_labels, unit):
    x0, x1, y0, y1 = 82, 636, 392, 55
    elements = [text(x0, 32, unit, weight=600)]
    for index, label in enumerate(y_labels):
        y = round(y0 - index * (y0 - y1) / (len(y_labels) - 1), 1)
        elements.extend((path(f'M{x0} {y} H{x1}', GRID),
                         text(x0 - 10, y + 5, label, anchor='end', color=MUTED)))
    for index, label in enumerate(x_labels):
        x = round(x0 + index * (x1 - x0) / (len(x_labels) - 1), 1)
        elements.extend((path(f'M{x} {y0} V{y1}', GRID),
                         text(x, y0 + 25, label, anchor='middle', color=MUTED)))
    elements.append(path(f'M{x0} {y1} V{y0} H{x1}', AXIS, 1.5))
    return elements


def project(scan_box, x, y):
    left, top, right, bottom = scan_box
    return (round(82 + 554 * (x - left) / (right - left), 1),
            round(55 + 337 * (y - top) / (bottom - top), 1))


def trace(scan_box, points):
    return 'M' + ' L'.join(f'{x} {y}' for x, y in (project(scan_box, *p) for p in points))


def draw_effort():
    box = (197, 180, 500, 527)
    samples = ((213, 514), (230, 523), (232, 490), (245, 491), (256, 517),
               (271, 509), (282, 486), (363, 449), (403, 366), (474, 231))
    trend = ((197, 527), (216, 516), (240, 502), (260, 491), (280, 479),
             (300, 466), (320, 451), (340, 433), (360, 412), (380, 389),
             (403, 366), (420, 342), (440, 309), (457, 276), (474, 231),
             (484, 202), (491, 180))
    elements = axes([str(i) for i in range(0, 701, 100)],
                    [f'{i:,}' for i in range(0, 8001, 1000)], '工作量（人月）')
    linear_style = (MUTED, 2, '10 6')
    trend_style = (BLUE, 3)
    elements.extend((path(trace(box, ((197, 527), (500, 381))), *linear_style),
                     path(trace(box, trend), *trend_style)))
    elements.extend(dot(*project(box, *point), INK) for point in samples)
    arrow_x, arrow_y = project(box, 491, 225)
    elements.extend((path(f'M{arrow_x} {arrow_y + 13} v-13 m-4 4 l4 -4 l4 4', RUST, 1.6),
                     text(565, 76, '尚未完成', anchor='end', color=RUST),
                     text(636, 445, '机器指令（千条）', anchor='end', weight=600)))
    elements.extend((path('M83 479 H115', *trend_style), text(124, 485, '实测趋势（1.5 次方）'),
                     path('M292 479 H324', *linear_style), text(333, 485, '线性估算（生产率不变）'),
                     dot(530, 479, INK), text(540, 485, '各项目实测值')))
    save(1, '程序规模与编程工作量的关系',
         '横轴是机器指令数（千条），纵轴是工作量（人月）。每个散点代表一个项目。'
         '实线表示实测趋势：工作量按指令条数的 1.5 次方增长。虚线表示假设生产率不变，工作量与指令条数成正比。'
         '右上方的箭头标出一个尚未完成的项目。',
         elements, 505)


def draw_summary():
    headers = ('任务', '程序单元', '程序员', '年数', '人年', '机器字数', '字/人年')
    rows = (
        ('运行', '50', '83', '4', '101', '52,000', '515'),
        ('维护', '36', '60', '4', '81', '51,000', '630'),
        ('编译器', '13', '9', '2.25', '17', '38,000', '2230'),
        ('语言转换（数据汇编）', '15', '13', '2.5', '11', '25,000', '2270'),
    )
    columns = (32, 249, 325, 397, 453, 528, 612)
    elements = ['<rect x="16" y="14" width="640" height="45" rx="9" fill="#e3eff6"/>']
    for row_index, row in enumerate((headers, *rows)):
        y = 43 + 42 * row_index
        for index, (x, label) in enumerate(zip(columns, row)):
            elements.append(text(x, y, label, anchor='start' if index == 0 else 'middle',
                                 weight=600 if row_index == 0 else 400))
        if 0 < row_index < len(rows):
            elements.append(path(f'M16 {y + 15} H656', GRID))
    save(2, '1 号 ESS 的四项编程任务',
         '按行列出运行、维护、编译器、语言转换四项任务的程序单元、人数、年数、人年、机器字数和字/人年。',
         elements, 232)


def draw_progress(number, label, scan_box, estimate, prediction, actual):
    months = ('', '3 月', '6 月', '9 月', '12 月', '3 月', '6 月', '9 月', '12 月')
    elements = axes(months, [str(i) for i in range(0, 61, 10)], '机器字（千字）')
    elements.extend((path(trace(scan_box, estimate), INK, 2.5),
                     path(trace(scan_box, prediction), RUST, 2.5, '8 6')))
    elements.extend(dot(*project(scan_box, *point), BLUE) for point in actual)
    elements.extend((path('M83 451 H115', INK, 2.5), text(124, 457, '每月估计的程序总规模'),
                     path('M320 451 H352', RUST, 2.5, '8 6'), text(361, 457, f'预测{label}进度'),
                     dot(490, 451, BLUE), text(500, 457, f'实际{label}进度')))
    save(number, f'ESS {label}进度的预测值与实际值',
         f'横轴是月份，纵轴是机器字（千字）。实线是每月估计的总规模，虚线是预测{label}进度，蓝色散点是实际{label}进度。',
         elements, 477)


def draw_ess():
    draw_progress(
        3, '编程', (107, 237, 583, 494),
        ((107, 293), (147, 306), (179, 295), (202, 317), (228, 311), (249, 312),
         (268, 326), (286, 321), (318, 298), (363, 293), (387, 279), (405, 275),
         (427, 259), (435, 265), (440, 262), (463, 271), (479, 268), (483, 266),
         (496, 272), (505, 267), (524, 271), (534, 265), (553, 260), (559, 266), (566, 269)),
        ((107, 480), (134, 470), (173, 438), (226, 394), (345, 299)),
        ((107, 476), (127, 459), (146, 446), (167, 437), (185, 421), (205, 421),
         (227, 402), (248, 395), (268, 387), (291, 384), (312, 369), (321, 357),
         (341, 352), (364, 337), (382, 333), (396, 325), (406, 315), (416, 309),
         (423, 290), (432, 293), (447, 288), (458, 289), (471, 288), (480, 285),
         (489, 285), (499, 290), (509, 287), (520, 281), (531, 274), (542, 271),
         (552, 268), (562, 273)),
    )
    draw_progress(
        4, '调试', (112, 634, 581, 891),
        ((112, 695), (150, 709), (186, 695), (202, 716), (228, 712), (242, 712),
         (265, 727), (286, 722), (320, 695), (357, 691), (389, 678), (405, 674),
         (425, 655), (433, 662), (440, 658), (464, 672), (477, 668), (484, 662),
         (498, 670), (506, 666), (516, 673), (547, 665), (556, 671)),
        ((280, 881), (295, 879), (319, 865), (340, 843), (354, 819), (367, 794),
         (379, 768), (393, 744), (406, 729), (423, 720), (438, 716), (457, 714),
         (479, 714)),
        ((270, 882), (289, 882), (308, 873), (323, 861), (342, 846), (356, 840),
         (381, 818), (400, 814), (407, 800), (418, 794), (423, 780), (438, 774),
         (447, 761), (456, 758), (464, 751), (480, 736), (491, 731), (499, 730),
         (510, 717), (517, 709), (524, 697), (536, 679), (547, 674)),
    )


if __name__ == '__main__':
    draw_effort()
    draw_summary()
    draw_ess()
