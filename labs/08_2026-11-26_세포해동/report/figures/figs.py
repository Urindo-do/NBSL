# lab08 원리 그림 — python3 figs.py  → 이 파일 옆에 f_*.png 저장
# 근거: ../../README.md. 모두 개념도이며 측정값이 아니다.
# BSC 비율은 WHO TB 핸드북 6.1.3, 동결 손상 두 갈래는 Wang 외(2023), 중탄산염 완충과 페놀레드 색은 ECACC 자료를 따랐다.
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from matplotlib.patches import FancyBboxPatch, Circle, FancyArrowPatch, Rectangle, Ellipse
import numpy as np
import os

OUT = os.path.dirname(os.path.abspath(__file__))
fp = '/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc'
fm.fontManager.addfont(fp)
plt.rcParams['font.family'] = fm.FontProperties(fname=fp).get_name()
plt.rcParams['axes.unicode_minus'] = False
INK = '#222'; BLUE = '#2f6db5'; LIQ = '#cfe3f7'; GRAY = '#999'; RED = '#c0392b'
GREEN = '#2e8b57'; ORG = '#e67e22'; PUR = '#7d3c98'; HEPA = '#d5f5e3'; CELL = '#f5cba7'


def arrow(ax, x1, y1, x2, y2, c=INK, lw=1.6, ms=12, style='-|>'):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=ms, color=c, lw=lw))


def box(ax, x, y, w, h, fc='white', ec=INK, lw=1.2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02,rounding_size=0.12', fc=fc, ec=ec, lw=lw))


def save(fig, name):
    fig.savefig(os.path.join(OUT, f'{name}.png'), dpi=220, bbox_inches='tight', facecolor='white')
    plt.close(fig)


# ---------- 1. 세포 실험 전 과정과 이번 단계 ----------
fig = plt.figure(figsize=(9.4, 2.7))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 19); ax.set_ylim(0, 5.4); ax.axis('off')
steps = [('① 동결 보관', '액체질소\n−196 °C', ''),
         ('② 해동', '빠르게 녹여\n배지에 옮김', 'now'),
         ('③ 배양', 'CO$_2$ 인큐베이터\n37 °C', ''),
         ('④ 계대배양', '꽉 차기 전에\n나눠 심기', 'next'),
         ('⑤ 물질 처리', '생체 재료·\n나노입자 적용', ''),
         ('⑥ 분석', '증식·분화·생존\n단백질·유전자', '')]
w, gap = 2.75, 0.42
for i, (t, d, st) in enumerate(steps):
    x = 0.2 + i * (w + gap)
    fc = '#fdebd0' if st == 'now' else ('#eaf2fb' if st == 'next' else 'white')
    ec = ORG if st == 'now' else (BLUE if st == 'next' else INK)
    box(ax, x, 2.0, w, 2.3, fc=fc, ec=ec)
    ax.text(x + w / 2, 3.75, t, ha='center', va='center', fontsize=9.5, fontweight='bold')
    ax.text(x + w / 2, 2.8, d, ha='center', va='center', fontsize=8.3)
    if i < 5:
        arrow(ax, x + w + 0.03, 3.15, x + w + gap - 0.03, 3.15, ms=9)
ax.text(0.2 + (w + gap) + w / 2, 1.45, '이번 시연', ha='center', fontsize=9.5, color=ORG, fontweight='bold')
ax.text(0.2 + 3 * (w + gap) + w / 2, 1.45, '다음 회차', ha='center', fontsize=9.5, color=BLUE, fontweight='bold')
ax.text(9.5, 0.55, '⑤·⑥은 연구실 세포 실험의 최종 목적으로 수업에서 설명만 들었다', ha='center', fontsize=8.5, color='#555')
save(fig, 'f_flow')


# ---------- 2. Class II A2 생물안전작업대 기류 (옆에서 본 개념도) ----------
fig = plt.figure(figsize=(8.6, 5.0))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 13); ax.set_ylim(0, 8.2); ax.axis('off')
# 캐비닛 몸체: 뒤쪽(왼쪽)이 뒷벽, 오른쪽이 앞면(작업자 쪽)
ax.plot([1.0, 1.0], [1.0, 6.6], color=INK, lw=1.6)            # 바깥 뒷벽
ax.plot([1.0, 8.6], [1.0, 1.0], color=INK, lw=1.6)            # 바닥
ax.plot([1.0, 8.6], [6.6, 6.6], color=INK, lw=1.6)            # 천장
ax.plot([1.6, 1.6], [1.6, 5.2], color=INK, lw=1.0)            # 안쪽 뒷벽 (뒤쪽 통로)
ax.plot([1.6, 7.9], [1.6, 1.6], color=INK, lw=1.0)            # 작업면
ax.add_patch(Rectangle((1.6, 5.2), 6.3, 0.5, fc=HEPA, ec=INK)); ax.text(4.75, 5.33, '공급 HEPA', ha='center', fontsize=9)
ax.add_patch(Rectangle((2.6, 6.6), 2.6, 0.45, fc=HEPA, ec=INK)); ax.text(3.9, 6.68, '배기 HEPA', ha='center', fontsize=9)
ax.plot([8.6, 8.6], [3.3, 6.6], color='#5d6d7e', lw=3); ax.text(8.8, 5.6, '앞유리(새시)', fontsize=8.5, color='#5d6d7e')
ax.add_patch(Rectangle((7.9, 1.0), 0.7, 0.6, fc='#666', ec=INK)); ax.text(8.25, 0.55, '앞쪽 그릴', ha='center', fontsize=8.5)
# 하강 기류
for x in (2.4, 3.3, 6.5, 7.4):
    arrow(ax, x, 5.1, x, 2.2, c=GREEN, lw=1.5, ms=10)
ax.text(4.9, 3.9, '하강 기류\n(HEPA를 거친 공기)', ha='center', va='center', fontsize=8.5, color=GREEN)
# 앞쪽 절반은 앞쪽 그릴로, 작업면 아래 통로를 지나 뒤로
arrow(ax, 7.75, 2.1, 8.15, 1.65, c=GREEN, lw=1.3, ms=9)
ax.plot([8.25, 1.3], [1.3, 1.3], color=GRAY, lw=1.2, ls='--')
# 실내 공기 흡입
arrow(ax, 11.0, 2.4, 8.75, 1.6, c=BLUE, lw=1.8)
ax.text(9.3, 2.75, '실내 공기\n흡입', fontsize=9, color=BLUE)
# 작업면 위에서 앞뒤로 나뉨
arrow(ax, 2.2, 2.0, 1.35, 2.0, c=GREEN, lw=1.3, ms=9)
ax.text(0.95, 0.35, '작업면 위에서 앞뒤 그릴로 약 절반씩 → 작업면 아래·뒤쪽 통로로 모임', fontsize=8, color='#555')
# 뒤쪽 통로를 따라 위로 → 공급/배기로 나뉨
arrow(ax, 1.3, 2.3, 1.3, 5.9, c=GRAY, lw=1.5, ms=10)
arrow(ax, 1.5, 6.15, 2.6, 6.15, c=GRAY, lw=1.3, ms=9)
ax.text(5.6, 6.12, '60~70 % 재순환 → 공급 HEPA', fontsize=8.5, color='#555')
arrow(ax, 3.9, 7.05, 3.9, 7.8, c=GRAY, lw=1.4)
ax.text(4.1, 7.5, '30~40 % 배기', fontsize=8.5, color='#555')
# 시료와 작업자
ax.add_patch(Rectangle((4.2, 1.6), 1.4, 0.45, fc=LIQ, ec=INK)); ax.text(4.9, 2.3, '플라스크', ha='center', fontsize=8.5)
ax.add_patch(Circle((12.0, 4.2), 0.42, fc=CELL, ec=INK)); ax.add_patch(Rectangle((11.6, 1.0), 0.8, 2.75, fc=CELL, ec=INK))
ax.text(12.0, 0.55, '작업자', ha='center', fontsize=9)
save(fig, 'f_bsc')


# ---------- 3. CO$_2$–중탄산염 완충과 페놀레드 ----------
fig = plt.figure(figsize=(9.2, 3.8))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 18); ax.set_ylim(0, 7.4); ax.axis('off')
# 인큐베이터 기체층 / 배지
box(ax, 0.3, 4.4, 9.4, 2.4, fc='#f4f6f7')
ax.text(5.0, 6.25, '인큐베이터 기체: CO$_2$ 5~10 %', ha='center', fontsize=10)
ax.add_patch(Rectangle((0.3, 0.6), 9.4, 3.6, fc='#f9d7d3', ec=INK, lw=1.2))
ax.text(5.0, 0.95, '배지 (NaHCO$_3$ 44 mM, 페놀레드)', ha='center', fontsize=9.5)
ax.text(1.0, 5.15, 'CO$_2$ (기체)', fontsize=10)
arrow(ax, 1.9, 4.95, 1.9, 3.6, c=INK, lw=1.4, style='<|-|>')
ax.text(5.0, 2.75, 'CO$_2$ + H$_2$O  ⇌  H$_2$CO$_3$  ⇌  H$^+$ + HCO$_3^-$', ha='center', fontsize=11.5)
ax.text(5.0, 1.75, 'CO$_2$가 늘면 오른쪽으로 → H$^+$ 증가 → pH 하락\nCO$_2$가 빠지면 왼쪽으로 → pH 상승', ha='center', fontsize=8.6, color='#444')
# 페놀레드 색 띠
cols = [('#e8c547', '노랑\npH 너무 낮음'), ('#e2603f', '주황빛 빨강\n생리적 pH'), ('#a3307d', '보라\npH 너무 높음')]
for i, (c, lab) in enumerate(cols):
    x = 10.8 + i * 2.35
    ax.add_patch(Rectangle((x, 3.2), 1.9, 1.5, fc=c, ec=INK))
    ax.text(x + 0.95, 2.45, lab, ha='center', va='center', fontsize=8.3)
ax.text(13.85, 5.35, '페놀레드 색으로 보는 배지 pH', ha='center', fontsize=10)
arrow(ax, 10.8, 1.5, 17.6, 1.5, c=GRAY, lw=1.2, ms=9)
ax.text(14.2, 1.0, 'pH 높음 →', ha='center', fontsize=8.5, color='#555')
save(fig, 'f_buffer')


# ---------- 4. 동결 손상 두 갈래와 DMSO ----------
fig, axs = plt.subplots(1, 3, figsize=(9.6, 3.6))
for ax in axs:
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis('off')

def ice(ax, x, y, s=0.55):
    t = np.linspace(0, 2 * np.pi, 7)
    ax.fill(x + s * np.cos(t), y + s * np.sin(t), fc='#d6eaf8', ec=BLUE, lw=1)

# (a) 너무 느린 냉각: 세포 밖 얼음, 남은 용액 농축 → 탈수
ax = axs[0]
ax.add_patch(Rectangle((0.3, 1.6), 9.4, 6.8, fc='#fdf2e9', ec=INK))
for (x, y) in [(1.2, 2.4), (2.4, 7.4), (8.6, 2.3), (8.7, 7.3), (1.3, 5.1), (8.6, 4.9), (5.0, 7.6), (5.0, 2.3)]:
    ice(ax, x, y)
ax.add_patch(Ellipse((5.0, 5.0), 3.0, 2.0, fc=CELL, ec=INK))
for a in (0, 90, 180, 270):
    r = np.deg2rad(a); arrow(ax, 5 + 1.25 * np.cos(r), 5 + 0.85 * np.sin(r), 5 + 2.2 * np.cos(r), 5 + 1.6 * np.sin(r), c=BLUE, lw=1.1, ms=8)
ax.text(5.0, 9.2, '(a) 너무 느리게 얼림', ha='center', fontsize=9.5)
ax.text(5.0, 0.6, '밖이 먼저 얼어 남은 용액이 진해짐\n→ 물이 빠져나가 세포 수축 (용액 효과)', ha='center', fontsize=7.8)

# (b) 너무 빠른 냉각: 세포 안 얼음
ax = axs[1]
ax.add_patch(Rectangle((0.3, 1.6), 9.4, 6.8, fc='#fdf2e9', ec=INK))
ax.add_patch(Ellipse((5.0, 5.0), 4.2, 3.0, fc=CELL, ec=INK))
for (x, y) in [(4.2, 5.4), (5.6, 4.6), (5.2, 5.8)]:
    ice(ax, x, y, 0.45)
ax.text(5.0, 9.2, '(b) 너무 빠르게 얼림', ha='center', fontsize=9.5)
ax.text(5.0, 0.6, '세포 안의 물이 빠져나갈 틈 없이 얼어\n세포 안 얼음 결정이 구조를 망가뜨림', ha='center', fontsize=7.8)

# (c) DMSO: 세포 안으로 들어가 자유수를 줄임
ax = axs[2]
ax.add_patch(Rectangle((0.3, 1.6), 9.4, 6.8, fc='#fdf2e9', ec=INK))
ax.add_patch(Ellipse((5.0, 5.0), 3.8, 2.7, fc=CELL, ec=INK))
rng = np.random.default_rng(3)
for _ in range(14):
    x, y = rng.uniform(1.0, 9.0), rng.uniform(2.2, 7.8)
    ax.plot(x, y, 'o', ms=4, color=PUR)
for (x, y) in [(4.3, 5.3), (5.5, 4.6), (4.8, 4.3), (5.7, 5.5)]:
    ax.plot(x, y, 'o', ms=4, color=PUR)
arrow(ax, 8.2, 6.9, 6.5, 5.6, c=PUR, lw=1.2, ms=8)
ax.text(5.0, 9.2, '(c) DMSO가 있을 때', ha='center', fontsize=9.5)
ax.text(5.0, 0.6, '막을 지나 들어가 세포 안 자유수를 줄임\n→ 세포 안 얼음이 덜 생김 (●: DMSO)', ha='center', fontsize=7.8)
fig.tight_layout(w_pad=0.6)
save(fig, 'f_cryo')
