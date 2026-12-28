"""Regenerate the milestone report: python scripts/draw_ch14_figures.py.

Rows, dates and status codes are transcribed from PDF page 173 (book page 159).
Missing dates and empty columns in the source are left blank.
"""

from html import escape
from pathlib import Path


HEADERS = (
    '项目', '地点', '承诺/宣布/发布', '目标/可用/批准', '规格/可用/批准',
    '手册（SLR）/可用/批准', 'Alpha 测试/进入/退出', '构件测试/开始/完成',
    '系统测试/开始/完成', '公告/可用/批准', 'Beta 测试/进入/退出',
)

LEVELS = (
    ('12K 设计级别（E）', (
        '汇编|San Jose|04/--/4 C;12/31/5|10/28/4 C|10/13/4 C;01/11/5|11/13/4 C;11/18/4 A|01/15/5 C;02/22/5|09/01/5;11/30/5',
        'FORTRAN|POK|04/--/4 C;12/31/5|10/28/4 C|10/21/4 C;01/22/5|12/17/4 C;12/19/4 A|01/15/5 C;02/22/5|09/01/5;11/30/5',
        'COBOL|Endicott|04/--/4 C;12/31/5|10/28/4 C|10/15/4 C;01/20/5 A|11/17/4 C;12/08/4 A|01/15/5 C;02/22/5|09/01/5;11/30/5',
        'RPG|San Jose|04/--/4 C;12/31/5|10/28/4 C|09/30/4 C;01/05/5 A|12/02/4 C;01/18/5 A|01/15/5 C;02/22/5|09/01/5;11/30/5',
        '实用程序|Time/Life|04/--/4 C;12/31/5|06/24/4 C||11/20/4 C;11/30/4 A||09/01/5;11/30/5',
        '排序 1|POK|04/--/4 C;12/31/5|10/28/4 C|10/19/4 C;01/11/5|11/12/4 C;11/30/4 A|01/15/5 C;03/22/5|09/01/5;11/30/5',
        '排序 2|POK|04/--/4 C;06/30/6|10/28/4 C|10/19/4 C;01/11/5|11/12/4 C;11/30/4 A|01/15/5 C;03/22/5|03/01/6;05/30/6',
    )),
    ('44K 设计级别（F）', (
        '汇编|San Jose|04/--/4 C;12/31/5|10/28/4 C|10/13/4 C;01/11/5|11/13/4 C;11/18/4 A|02/15/5;03/22/5|09/01/5;11/30/5',
        'COBOL|Time/Life|04/--/4 C;06/30/6|10/28/4 C|10/15/4 C;01/20/5 A|11/17/4 C;12/08/4 A|02/15/5;03/22/5|03/01/6;05/30/6',
        'NPL|Hursley|04/--/4 C;03/31/6|10/28/4 C||||',
        '2250|Kingston|03/30/4 C;03/31/6|11/05/4 C|12/08/4 C;01/04/5|01/12/5 C;01/29/5|01/04/5 C;01/29/5|01/03/6;NE',
        '2280|Kingston|06/30/4 C;09/30/6|11/05/4 C|||04/01/5;04/30/5|01/28/6;NE',
    )),
    ('200K 设计级别（H）', (
        '汇编|Time/Life||10/28/4 C||||',
        'FORTRAN|POK|04/--/4 C;06/30/6|10/28/4 C|10/16/4 C;01/11/5|11/11/4 C;12/10/4 A|02/15/5;03/22/5|03/01/6;05/30/6',
        'NPL|Hursley|04/--/4 C;03/31/7|10/28/4 C|||07/--/5|01/--/7',
        'NPL H|POK|04/--/4 C|03/30/4 C|||02/01/5;04/01/5|10/15/5;12/15/5',
    )),
)


def draw_report():
    columns = [30 + 121 * index for index in range(len(HEADERS))]
    elements = [
        '<text x="30" y="40" font-size="26" font-weight="700">System/360 进展汇总</text>',
        '<text x="30" y="70" font-size="19">OS/360 语言处理程序与服务程序 · 截至 1965 年 2 月 1 日</text>',
        '<text x="30" y="100" fill="#475569">A = 批准　　C = 完成　　* = 修订后的计划日期　　NE = 尚未确定</text>',
        '<rect x="20" y="119" width="1331" height="73" rx="9" fill="#eaf3f8"/>',
    ]
    for x, header in zip(columns, HEADERS):
        for line, label in enumerate(header.split('/')):
            elements.append(f'<text x="{x}" y="{140 + 20 * line}" font-weight="650">{label}</text>')
    elements.append('<text x="30" y="216" font-size="18" font-weight="700">操作系统</text>')

    y = 230
    for label, rows in LEVELS:
        elements.append(f'<rect x="20" y="{y}" width="1331" height="32" rx="6" fill="#f0f4f8"/>')
        elements.append(f'<text x="30" y="{y + 22}" fill="#1d5674" font-weight="650">{label}</text>')
        y += 32
        for row in rows:
            project, location, commitment, objective, specs, slr, alpha, beta = row.split('|')
            cells = (project, location, commitment, objective, specs, slr, alpha, '', '', '', beta)
            for x, cell in zip(columns, cells):
                for line, value in enumerate(cell.split(';')):
                    if value:
                        elements.append(f'<text x="{x}" y="{y + 19 + 18 * line}">{escape(value)}</text>')
            y += 45
            elements.append(f'<path d="M20 {y} H1351" stroke="#dae2e9"/>')

    height = y + 20
    content = '\n    '.join(elements)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="1371" height="{height}" viewBox="0 0 1371 {height}" role="img" aria-labelledby="title description">
  <title id="title">System/360 项目里程碑报告摘录</title>
  <desc id="description">截至 1965 年 2 月 1 日，按 E、F、H 三个设计级别列出语言处理程序和服务程序。表中保留了原报告所列里程碑的日期、状态和空白项。</desc>
  <rect width="1371" height="{height}" rx="16" fill="white"/>
  <g font-family="system-ui, Microsoft YaHei, PingFang SC, sans-serif" font-size="16" font-variant-numeric="tabular-nums" fill="#17273b">
    {content}
  </g>
</svg>
'''
    figures = Path(__file__).resolve().parents[1] / 'docs' / 'figures'
    (figures / 'fg14-1.svg').write_text(svg, encoding='utf-8', newline='\r\n')


if __name__ == '__main__':
    draw_report()
