#!/usr/bin/env python3
"""Warm Cream Hand-Drawn Ink Editorial SVG builder for ai-creator-writer (cross-platform)."""
import html
import math

INK = "#161616"
RED = "#9E1C1C"
PAPER = "#FAF3E6"
SERIF_STACK = '"Songti SC", "STSong", "Noto Serif CJK SC", "Source Han Serif SC", "SimSun", Georgia, serif'
SANS_STACK = "'PingFang SC', 'Noto Sans CJK SC', 'Microsoft YaHei', sans-serif"


def wrap_svg(title, takeaway, body_svg, width=760, height=430, underline_w=None):
    if underline_w is None:
        est = sum(33 if ord(c) > 127 else 19 for c in title)
        underline_w = max(120, min(520, est + 14))
    u_x1 = 44
    u_x2 = u_x1 + underline_w
    u_mid = (u_x1 + u_x2) / 2
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="{width}" height="{height}">
  <defs>
    <style>
      .hd-title {{
        font-family: {SERIF_STACK};
        font-size: 32px; font-weight: 900; fill: {INK}; letter-spacing: 1px;
      }}
      .hd-sub {{
        font-family: {SERIF_STACK};
        font-size: 21px; font-weight: 700; fill: {INK};
      }}
      .hd-node {{
        font-family: {SERIF_STACK};
        font-size: 20px; font-weight: 700; fill: {INK};
      }}
      .hd-node-sm {{
        font-family: {SERIF_STACK};
        font-size: 16.5px; font-weight: 700; fill: {INK};
      }}
      .hd-node-red {{
        font-family: {SERIF_STACK};
        font-size: 20px; font-weight: 900; fill: {RED};
      }}
      .hd-foot {{
        font-family: {SERIF_STACK};
        font-size: 20px; font-weight: 600; fill: #1F1D1A; letter-spacing: 0.4px;
      }}
    </style>
    <filter id="inkRough" x="-10%" y="-10%" width="120%" height="120%">
      <feTurbulence type="fractalNoise" baseFrequency="0.042" numOctaves="3" seed="7" result="noise"/>
      <feDisplacementMap in="SourceGraphic" in2="noise" scale="1.9" xChannelSelector="R" yChannelSelector="G"/>
    </filter>
    <filter id="paperGrain" x="0%" y="0%" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.75" numOctaves="3" seed="11" result="grain"/>
      <feColorMatrix type="matrix" values="0 0 0 0 0.45  0 0 0 0 0.36  0 0 0 0 0.24  0 0 0 0.032 0"/>
    </filter>
  </defs>

  <rect width="{width}" height="{height}" fill="{PAPER}"/>
  <rect width="{width}" height="{height}" filter="url(#paperGrain)" opacity="0.9"/>

  <text x="44" y="64" class="hd-title">{html.escape(title)}</text>
  <path d="M {u_x1} 78 Q {u_mid:.1f} 75.5 {u_x2} 77.5" fill="none" stroke="{INK}" stroke-width="2.6" stroke-linecap="round" filter="url(#inkRough)"/>

  <g filter="url(#inkRough)">
    {body_svg}
  </g>

  <text x="44" y="{height - 32}" class="hd-foot">{html.escape(takeaway)}</text>
</svg>
'''


def pill(cx, cy, w, h, text, accent=False, font_cls=None):
    x = cx - w / 2
    y = cy - h / 2
    stroke = RED if accent else INK
    sw = 2.8 if accent else 2.5
    cls = font_cls or ("hd-node-red" if accent else "hd-node")
    return (
        f'<rect x="{x:.1f}" y="{y:.1f}" width="{w}" height="{h}" rx="12" '
        f'fill="{PAPER}" stroke="{stroke}" stroke-width="{sw}"/>'
        f'<text x="{cx}" y="{cy + 7}" text-anchor="middle" class="{cls}" filter="none">{html.escape(text)}</text>'
    )


def oval(cx, cy, rx, ry, text, accent=False):
    stroke = RED if accent else INK
    sw = 3.0 if accent else 2.6
    cls = "hd-node-red" if accent else "hd-node"
    return (
        f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" '
        f'fill="{PAPER}" stroke="{stroke}" stroke-width="{sw}"/>'
        f'<text x="{cx}" y="{cy + 7}" text-anchor="middle" class="{cls}" filter="none">{html.escape(text)}</text>'
    )


def arrow_h(x1, y, x2, accent=False):
    c = RED if accent else INK
    sw = 3.0 if accent else 2.7
    if x2 > x1:
        head = f'M {x2-11} {y-7} L {x2} {y} L {x2-11} {y+7}'
    else:
        head = f'M {x2+11} {y-7} L {x2} {y} L {x2+11} {y+7}'
    return (
        f'<path d="M {x1} {y} Q {(x1+x2)/2:.1f} {y-1.5} {x2} {y}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>'
        f'<path d="{head}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def curved_arrow(x1, y1, cx, cy, x2, y2, accent=False):
    c = RED if accent else INK
    sw = 3.0 if accent else 2.7
    ang = math.atan2(y2 - cy, x2 - cx)
    L = 13
    a1 = ang + math.pi * 0.78
    a2 = ang - math.pi * 0.78
    hx1, hy1 = x2 + L * math.cos(a1), y2 + L * math.sin(a1)
    hx2, hy2 = x2 + L * math.cos(a2), y2 + L * math.sin(a2)
    return (
        f'<path d="M {x1} {y1} Q {cx} {cy} {x2} {y2}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round"/>'
        f'<path d="M {hx1:.1f} {hy1:.1f} L {x2} {y2} L {hx2:.1f} {hy2:.1f}" fill="none" stroke="{c}" stroke-width="{sw}" stroke-linecap="round" stroke-linejoin="round"/>'
    )


def icon_doc_check(cx, cy, scale=1.0):
    return f'''<g transform="translate({cx},{cy}) scale({scale})">
      <rect x="-24" y="-28" width="44" height="54" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="2.6" transform="rotate(6)"/>
      <rect x="-28" y="-32" width="46" height="56" rx="4" fill="{PAPER}" stroke="{INK}" stroke-width="2.8" transform="rotate(-4)"/>
      <line x1="-16" y1="-16" x2="6" y2="-16" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>
      <line x1="-16" y1="-4" x2="4" y2="-4" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>
      <line x1="-16" y1="8" x2="-4" y2="8" stroke="{INK}" stroke-width="2.5" stroke-linecap="round"/>
      <path d="M -2 6 L 4 14 L 15 -1" fill="none" stroke="{RED}" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"/>
    </g>'''


def icon_coin(cx, cy, scale=1.0):
    return f'''<g transform="translate({cx},{cy}) scale({scale})">
      <ellipse cx="0" cy="8" rx="28" ry="15" fill="{PAPER}" stroke="{INK}" stroke-width="2.6"/>
      <rect x="-28" y="0" width="56" height="8" fill="{PAPER}"/>
      <line x1="-28" y1="0" x2="-28" y2="8" stroke="{INK}" stroke-width="2.6"/>
      <line x1="28" y1="0" x2="28" y2="8" stroke="{INK}" stroke-width="2.6"/>
      <ellipse cx="0" cy="0" rx="28" ry="15" fill="{PAPER}" stroke="{INK}" stroke-width="2.8"/>
      <path d="M -7 -7 L 0 0 L 7 -7 M 0 0 L 0 9 M -7 1 L 7 1 M -7 5 L 7 5" fill="none" stroke="{INK}" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/>
    </g>'''


def icon_laptop_ai(cx, cy, label="AI", scale=1.0):
    return f'''<g transform="translate({cx},{cy}) scale({scale})">
      <rect x="-46" y="-36" width="92" height="62" rx="6" fill="{PAPER}" stroke="{INK}" stroke-width="2.8"/>
      <path d="M -56 26 L 56 26 L 46 38 L -46 38 Z" fill="{PAPER}" stroke="{INK}" stroke-width="2.8" stroke-linejoin="round"/>
      <rect x="-22" y="-22" width="44" height="34" rx="5" fill="{PAPER}" stroke="{INK}" stroke-width="2.4"/>
      <line x1="-10" y1="-22" x2="-10" y2="-29" stroke="{INK}" stroke-width="2.2"/>
      <line x1="0" y1="-22" x2="0" y2="-29" stroke="{INK}" stroke-width="2.2"/>
      <line x1="10" y1="-22" x2="10" y2="-29" stroke="{INK}" stroke-width="2.2"/>
      <line x1="-10" y1="12" x2="-10" y2="19" stroke="{INK}" stroke-width="2.2"/>
      <line x1="0" y1="12" x2="0" y2="19" stroke="{INK}" stroke-width="2.2"/>
      <line x1="10" y1="12" x2="10" y2="19" stroke="{INK}" stroke-width="2.2"/>
      <line x1="-22" y1="-10" x2="-29" y2="-10" stroke="{INK}" stroke-width="2.2"/>
      <line x1="-22" y1="0" x2="-29" y2="0" stroke="{INK}" stroke-width="2.2"/>
      <line x1="22" y1="-10" x2="29" y2="-10" stroke="{INK}" stroke-width="2.2"/>
      <line x1="22" y1="0" x2="29" y2="0" stroke="{INK}" stroke-width="2.2"/>
      <text x="0" y="2" text-anchor="middle" style="font-size:18px;font-weight:900;fill:{INK};font-family:{SANS_STACK};">{label}</text>
    </g>'''


def icon_shield_check(cx, cy, scale=1.0):
    return f'''<g transform="translate({cx},{cy}) scale({scale})">
      <path d="M 0 -42 L 36 -28 L 36 4 C 36 28 18 42 0 50 C -18 42 -36 28 -36 4 L -36 -28 Z"
            fill="{PAPER}" stroke="{INK}" stroke-width="2.8" stroke-linejoin="round"/>
      <path d="M -14 4 L -3 16 L 17 -10" fill="none" stroke="{RED}" stroke-width="3.8" stroke-linecap="round" stroke-linejoin="round"/>
    </g>'''


def icon_person(cx, cy, female=False, scale=1.0):
    if not female:
        hair = f'<path d="M -24 -12 C -28 -34 -8 -44 10 -40 C 26 -36 30 -18 24 -8 C 16 -22 -14 -24 -24 -12 Z" fill="{INK}"/>'
    else:
        hair = (
            f'<path d="M -26 -8 C -28 -36 -6 -44 12 -40 C 30 -34 32 -6 28 14 C 22 18 16 14 14 8 C 18 -14 8 -26 -14 -20 C -20 -16 -22 -4 -26 -8 Z" fill="{INK}"/>'
            f'<path d="M -24 -4 C -30 8 -26 20 -18 18" fill="none" stroke="{INK}" stroke-width="3.2" stroke-linecap="round"/>'
        )
    return f'''<g transform="translate({cx},{cy}) scale({scale})">
      <circle cx="0" cy="-10" r="24" fill="{PAPER}" stroke="{INK}" stroke-width="2.8"/>
      {hair}
      <circle cx="-8" cy="-10" r="2.5" fill="{INK}"/>
      <circle cx="7" cy="-10" r="2.5" fill="{INK}"/>
      <path d="M -5 1 Q 1 6 7 1" fill="none" stroke="{INK}" stroke-width="2.4" stroke-linecap="round"/>
      <path d="M -32 46 C -28 20 -14 14 0 14 C 14 14 28 20 32 46" fill="{PAPER}" stroke="{INK}" stroke-width="2.8" stroke-linecap="round"/>
    </g>'''
