"""Regenerate chapter 15's program listings: python scripts/draw_ch15_figures.py.

The flow chart and program segments are transcribed from PDF pages 184–185.
The annotated sort listing is from page 187; its prose comments are translated.
"""

from html import escape
from pathlib import Path


FIGURES = Path(__file__).resolve().parents[1] / 'docs' / 'figures'
INK = '#17273b'
MUTED = '#475569'
AXIS = '#526074'
BLUE = '#1d5674'
WIDTH = 1150


def text(x, y, content, *, color=INK, size=16, anchor='start', code=False):
    style = ' font-family="Consolas, monospace" xml:space="preserve"' if code else ''
    return (f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" '
            f'text-anchor="{anchor}"{style}>{escape(content)}</text>')


def line(commands, *, arrow=False, color=AXIS):
    marker = ' marker-end="url(#arrow)"' if arrow else ''
    return f'<path d="{commands}" stroke="{color}" stroke-width="1.6" fill="none"{marker}/>'


def save(number, title, description, height, elements):
    content = '\n    '.join(elements)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{height}" viewBox="0 0 {WIDTH} {height}" role="img" aria-labelledby="title description">
  <title id="title">{escape(title)}</title>
  <desc id="description">{escape(description)}</desc>
  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="8" markerHeight="8" orient="auto" markerUnits="userSpaceOnUse">
      <path d="M1 1 L9 5 L1 9" fill="none" stroke="{AXIS}" stroke-width="1.6"/>
    </marker>
  </defs>
  <rect width="{WIDTH}" height="{height}" rx="16" fill="white"/>
  <g font-family="system-ui, Microsoft YaHei, PingFang SC, sans-serif">
    {content}
  </g>
</svg>
'''
    (FIGURES / f'fg15-{number}.svg').write_text(svg, encoding='utf-8', newline='\r\n')


FLOW_PROGRAM = """PGM4: PROCEDURE OPTIONS (MAIN);

                 DECLARE SALEFL FILE
                 RECORD
                 INPUT
                 ENVIRONMENT (F(80) MEDIUM (SYSIPT,2501));
        DECLARE PRINT4 FILE
                 RECORD
                 OUTPUT
                 ENVIRONMENT (F(132) MEDIUM (SYSLST,1403) CTLASA);
        DECLARE 01 SALESCARD,
                 03 BLANK1              CHARACTER (9),
                 03 SALESNUM            PICTURE '9999',
                 03 NAME                CHARACTER (25),
                 03 BLANK2              CHARACTER (7),
                 03 CURRENT_SALES       PICTURE '9999V99',
                 03 BLANK3              CHARACTER (29);
        DECLARE 01 SALESLIST,
                 03 CONTROL             CHARACTER (1) INITIAL (' '),
                 03 SALESNUM_OUT        PICTURE 'ZZZ9',
                 03 FILLER1             CHARACTER (5) INITIAL (' '),
                 03 NAME_OUT            CHARACTER (25),
                 03 FILLER2             CHARACTER (5) INITIAL (' '),
                 03 CURRENT_OUT         PICTURE 'Z,ZZZV.99',
                 03 FILLER3             CHARACTER (5) INITIAL (' '),
                 03 PERCENT             PICTURE 'Z9',
                 03 SIGN                CHARACTER (1) INITIAL ('%'),
                 03 FILLER4             CHARACTER (5) INITIAL (' '),
                 03 COMMISSION          PICTURE 'Z,ZZZV.99',
                 03 FILLER5             CHARACTER (63) INITIAL (' ');

        OPEN FILE (SALEFL),FILE (PRINT4);
                 ON ENDFILE (SALEFL) GO TO ENDOFJOB;"""

LOOP_PROGRAM = """READ_CARD:
         READ FILE (SALEFL) INTO (SALESCARD);
         IF CURRENT_SALES < 1000.00 THEN GO TO UNDER_QUOTA
         SALESNUM_OUT=SALESNUM;
         NAME_OUT=NAME;
         CURRENT_OUT=CURRENT_SALES;
         PERCENT=5;
         COMMISSION=CURRENT_SALES*.05;
         WRITE FILE (PRINT4) FROM (SALESLIST);
         GO TO READ_CARD;"""


def draw_flow_comparison():
    nodes = (
        ('A3', 107, 'start', ('开始',)),
        ('B3', 211, 'process', ('定义输入和', '输出文件')),
        ('C3', 315, 'process', ('打开文件',)),
        ('D3', 419, 'io', ('读一张卡片',)),
        ('E3', 533, 'decision', ('最后一张', '卡片（/*）？')),
        ('F3', 682, 'decision', ('销售额和', '1000.00 比较')),
        ('G3', 806, 'process', ('销售员、姓名、', '本期销售额填入输出')),
        ('H3', 910, 'process', ('比例设为 0.05',)),
        ('J3', 1014, 'process', ('本期销售额', '乘以 0.05')),
        ('K3', 1118, 'io', ('写出一行',)),
    )
    elements = [text(84, 35, '流程图', size=23), text(336, 35, '对应的 PL/I 程序', size=23),
                '<rect x="320" y="57" width="810" height="581" rx="12" fill="#f8fafc"/>',
                '<rect x="320" y="664" width="810" height="225" rx="12" fill="#f8fafc"/>',
                line('M168 107 V612 M168 635 V1169 M88 380 H168 M252 533 H269 M252 682 H269'),
                line('M335 82 H366', arrow=True), line('M457 872 H344 V692 H366', arrow=True),
                line('M452 732 H395', arrow=True)]
    for label, y, shape, labels in nodes:
        elements.append(f'<rect x="82" y="{y - 38}" width="172" height="76" rx="3" fill="none" stroke="{AXIS}" stroke-dasharray="6 4"/>')
        elements.append(text(87, y - 42, label, size=14, color=MUTED))
        if shape == 'decision':
            outline = f'<path d="M84 {y} L168 {y - 34} L252 {y} L168 {y + 34} Z"'
        elif shape == 'io':
            outline = f'<path d="M104 {y - 29} H250 L232 {y + 29} H86 Z"'
        else:
            radius = 29 if shape == 'start' else 0
            outline = f'<rect x="86" y="{y - 29}" width="164" height="58" rx="{radius}"'
        elements.append(f'{outline} fill="white" stroke="{AXIS}" stroke-width="1.6"/>')
        for index, content in enumerate(labels):
            elements.append(text(168, y + 5 + 19 * index - 9 * (len(labels) - 1), content, anchor='middle'))

    for x, y, label in ((68, 380, 'D3'), (286, 533, 'A-5'), (286, 682, 'A4'), (168, 1169, 'D3')):
        elements.append(f'<circle cx="{x}" cy="{y}" r="17" fill="#eaf3f8" stroke="{AXIS}"/>')
        elements.append(text(x, y + 5, label, anchor='middle', size=13))
    elements.extend((text(15, 353, '来自 K-3、D-4', size=13),
                     text(256, 521, '是', size=13), text(175, 589, '否', size=13),
                     text(256, 654, '小于 1000.00', size=13),
                     text(175, 732, '大于或等于', size=13), text(175, 749, '1000.00', size=13)))
    for listing, first_y, step in ((FLOW_PROGRAM, 87, 16), (LOOP_PROGRAM, 697, 20)):
        elements.extend(text(372, first_y + step * index, content, code=True)
                        for index, content in enumerate(listing.splitlines()) if content)
    save(2, '流程图与相应的 PL/I 程序对照',
         '左边是带 A3 至 K3 编号的流程图，含读卡、结束判断、销售额比较、计算和输出；右边是相应的 PL/I 片段和跳转箭头。',
         1210, elements)


# Each comment stays next to the code it describes, as in the printed listing.
SORT_DECLARATIONS = (
    ('DECLARE', ''),
    ('  (H,', '初始化 T 用的下标'),
    ('   I,', '将被替换的项的下标'),
    ('   J,', '节点 I 的分支起始下标'),
    ('   K) BINARY FIXED,', '输出向量的下标'),
    ('', ''),
    ('  (MINF,', '负无穷'),
    ('   PINF) BIT (48),', '正无穷'),
    ('', ''),
    ('   V (*)    BIT (*),', '传入的待排序向量，排序后返回'),
    ('', ''),
    ('   T (0:8190) BIT (48);', '工作区：待排序的向量用正无穷补齐，'),
    ('', '前面是用负无穷填满的较低各层。'),
)

SORT_BODY = (
    ('K0:  K = -1;', ''),
    ('K1:  I = 0;', ''),
    ('K3:  J = 2*I+1;', '令 J 遍历节点 I 的分支'),
    ('K7:  IF T(J) <= T(J+1)', '选较小的分支'),
    ('       THEN', ''),
    ('         DO;', ''),
    ('K11:       T(I) = T(J);', '替换'),
    ('K13:       IF T(I) = PINF THEN GO TO K16;', '遇到正无穷，替换结束'),
    ('K12:       I = J;', '设置上一层的下标'),
    ('         END;', ''),
    ('       ELSE', ''),
    ('         DO;', ''),
    ('K11A:      T(I) = T(J+1);', ''),
    ('K13A:      IF T(I) = PINF THEN GO TO K16;', ''),
    ('K12A:      I = J+1;', ''),
    ('         END;', ''),
    ('K14: IF 2*I < 8191 THEN GO TO K3;', '还没到顶层就回跳'),
    ('K15: T(I) = PINF;', '到了顶层，就用正无穷填上'),
    ('K16: IF T(0) = PINF THEN RETURN;', '检查排序是否结束'),
    ('K17: IF T(0) = MINF THEN GO TO K1;', '排除开始填入的占位值'),
    ('K18: K = K+1;', '存储下标加一'),
    ('     V(K) = T(0);  GO TO K1;', '存入输出项'),
    ('END QLTSRT7;', ''),
)


def annotation(number, x, y):
    return (f'<circle cx="{x}" cy="{y - 5}" r="10" fill="#eaf3f8" stroke="{BLUE}"/>'
            + text(x, y, str(number), color=BLUE, size=13, anchor='middle'))


def draw_sort_listing():
    elements = ['<rect x="16" y="16" width="1118" height="1465" rx="12" fill="#f8fafc"/>',
                text(56, 52, '//QLT4 JOB ...', code=True), annotation(1, 33, 52),
                text(56, 80, 'QLTSRT7: PROCEDURE (V);', code=True), annotation(2, 33, 80)]
    prose = (
        '对作为向量 V 传入的 2500 个六字节字段排序。',
        '本子程序独立编译，不是主过程，必须使用自动主存分配。',
        '',
        '算法采用 Brooks 和 Iverson 的《自动数据处理》第 350 页程序 7.23，修改如下：',
        '  步骤 2–12 按 M=2 简化；步骤 18 展开，显式给输出向量编下标。',
        '  排序键是整个字段；全 0 表示负无穷，全 1 表示正无穷。',
        '  本程序的语句标号对应于程序 7.23 的语句编号。',
        '  IF-THEN-ELSE 结构需要重复几行。',
        '',
        '要改变待排序向量的维数，必须改 T 的初始化；超过 4096 还得改 T 的大小。',
        '更通用的版本会把 V 的维数做成参数。',
        '',
        '传入的向量将被重新排好序的输出向量替换。',
    )
    elements.extend((text(56, 106, '/*', color=MUTED, code=True),
                     text(56, 406, '*/', color=MUTED, code=True),
                     annotation(3, 33, 130), annotation(4, 33, 196), annotation(5, 33, 218)))
    elements.extend(text(79, 130 + index * 22, content, color=MUTED)
                    for index, content in enumerate(prose) if content)
    elements.extend((text(56, 449, '/* 符号说明（下标从 0 开始） */', color=MUTED),
                     annotation(6, 33, 449)))
    for index, (code, comment) in enumerate(SORT_DECLARATIONS):
        y = 479 + index * 20
        if code:
            elements.append(text(56, y, code, code=True))
        if comment:
            elements.append(text(415, y, f'/* {comment} */', color=MUTED))
    elements.extend((text(56, 753, '/* 按需要初始化占位层、顶层和顶层中没有用到的部分。 */', color=MUTED),
                     annotation(7, 33, 783)))
    initialization = (
        "INIT: MINF= (48) '0'B;",
        "      PINF= (48) '1'B;",
        '',
        '      DO L=   0 TO 4094;  T(L) = MINF;       END;',
        '      DO L=   0 TO 2499;  T(L+4095) = V(L);  END;',
        '      DO L=6595 TO 8190;  T(L) = PINF;       END;',
    )
    elements.extend(text(56, 783 + index * 20, content, code=True)
                    for index, content in enumerate(initialization) if content)

    body_y = 920
    for index, (code, comment) in enumerate(SORT_BODY):
        y = body_y + 24 * index
        elements.append(text(56, y, code, code=True))
        if comment:
            elements.append(text(485, y, f'/* {comment} */', color=MUTED))
    elements.extend((annotation(8, 33, body_y), annotation(9, 131, body_y + 120),
                     annotation(10, 1046, body_y - 2), annotation(11, 568, body_y + 24),
                     annotation(12, 202, body_y + 97), annotation(12, 350, body_y + 504)))

    # Follow the source's right-margin arrows: ELSE, K16, K3, and K1.
    for commands in ('M970 987 H1008 V1155 H970', 'M970 1083 H994 V1347 H970',
                     'M970 1227 H984 V1347 H970', 'M970 1299 H1032 V963 H970',
                     'M970 1371 H1056 V939 H970', 'M970 1419 H1056 V939 H970'):
        elements.append(line(commands, arrow=True))
    elements.extend((text(1000, 981, '>', size=13), text(974, 1077, '+∞', size=13),
                     text(968, 1221, '+∞', size=13), text(982, 1293, '<', size=13),
                     text(970, 1365, '−∞', size=13)))
    save(3, '一段自文档化的 PL/I 程序',
         '排序子程序清单包含作业名、过程名、成段注释、符号说明、初始化和带标号的语句。右边的箭头标明控制流，圈号与正文的十二项技巧对应。',
         1497, elements)


if __name__ == '__main__':
    draw_flow_comparison()
    draw_sort_listing()
