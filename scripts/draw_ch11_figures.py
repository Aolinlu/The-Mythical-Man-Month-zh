"""Regenerate the schematic curve: python scripts/draw_ch11_figures.py."""

from pathlib import Path


def draw_bug_curve():
    # PDF page 135: a steep decline, a minimum three-fifths along the axis,
    # then a modest rise. The original figure has no numeric ticks.
    svg = '''<svg xmlns="http://www.w3.org/2000/svg" width="660" height="366" viewBox="0 0 660 366" role="img" aria-labelledby="title description">
  <title id="title">每月发现的缺陷数随版本使用时间的变化</title>
  <desc id="description">横轴是安装后的月数，纵轴是每月发现的缺陷数。缺陷数起初快速下降，降到低点后又开始上升。坐标轴没有数值刻度。</desc>
  <rect width="660" height="366" rx="16" fill="white"/>
  <path d="M82 54 V302 H620" fill="none" stroke="#526074" stroke-width="1.6"/>
  <path d="M82 71 C192 176 263 275 401 274 C480 274 557 250 620 225" fill="none" stroke="#1d5674" stroke-width="3.5" stroke-linecap="round"/>
  <g font-family="system-ui, Microsoft YaHei, PingFang SC, sans-serif" font-size="20" font-weight="600" fill="#17273b">
    <text x="82" y="35">每月发现的缺陷数</text>
    <text x="620" y="338" text-anchor="end">安装后的月数</text>
  </g>
</svg>
'''
    figures = Path(__file__).resolve().parents[1] / 'docs' / 'figures'
    (figures / 'fg11-2.svg').write_text(svg, encoding='utf-8', newline='\r\n')


if __name__ == '__main__':
    draw_bug_curve()
