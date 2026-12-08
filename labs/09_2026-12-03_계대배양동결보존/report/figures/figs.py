# lab09 원리 그림 — python3 figs.py  → 이 파일 옆에 f_*.png 저장
# 근거: ../../README.md. 모두 개념도·이론 개형이며 측정값이 아니다.
# 흐름은 수업 판서, 트립신·EDTA는 Sigma 프로토콜과 ATCC CRL-1658, RCF 식은 Thermo Fisher,
# 냉각 속도·보관 온도는 Nalgene/ATCC 동결 가이드와 Thermo Freezing Cells를 따랐다.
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
INK = '#222'; BLUE = '#2f6db5'; GRAY = '#999'; RED = '#c0392b'
GREEN = '#2e8b57'; ORG = '#e67e22'; PUR = '#7d3c98'; CELL = '#f5cba7'; MED = '#f9d5dc'


def arrow(ax, x1, y1, x2, y2, c=INK, lw=1.6, ms=12, style='-|>'):
    ax.add_patch(FancyArrowPatch((x1, y1), (x2, y2), arrowstyle=style, mutation_scale=ms, color=c, lw=lw))


def box(ax, x, y, w, h, fc='white', ec=INK, lw=1.2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle='round,pad=0.02,rounding_size=0.12', fc=fc, ec=ec, lw=lw))


def save(fig, name):
    fig.savefig(os.path.join(OUT, f'{name}.png'), dpi=220, bbox_inches='tight', facecolor='white')
    plt.close(fig)


# ---------- 1. 계대배양과 동결 보존의 흐름 (판서 기준) ----------
fig = plt.figure(figsize=(9.6, 4.4))
ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 20); ax.set_ylim(0, 9.2); ax.axis('off')
common = [('배양 중인\n플라스크', 'NIH/3T3'), ('배지 제거\nPBS 세척', ''), ('트립신', '37 °C, 2~3분'),
          ('원심분리', '1300 rpm'), ('세포 펠렛', '')]
w, gap, y0 = 2.9, 0.95, 5.4
xs = []
for i, (t, d) in enumerate(common):
    x = 0.2 + i * (w + gap - 0.05)
    xs.append(x)
    box(ax, x, y0, w, 1.9, fc='#f4f6f7')
    ax.text(x + w / 2, y0 + 1.22, t, ha='center', va='center', fontsize=9.6, fontweight='bold')
    if d:
        ax.text(x + w / 2, y0 + 0.38, d, ha='center', va='center', fontsize=8.3, color='#444')
    if i < 4:
        arrow(ax, x + w + 0.04, y0 + 0.95, x + w + gap - 0.1, y0 + 0.95, ms=9)
ax.text(10, 7.75, '공통 단계: 바닥에 붙은 세포를 떼어 모은다', ha='center', fontsize=10, color='#333')
px = xs[-1] + w / 2
# 분기 A (계대배양)
arrow(ax, px - 0.4, y0 - 0.05, 1.9, 3.68, c=BLUE, ms=10)
arrow(ax, px + 0.4, y0 - 0.05, 11.8, 3.68, c=PUR, ms=10)
A = [('+ 완전배지', '현탁액'), ('새 플라스크', '시딩'), ('배양 유지', '계대 번호 +1')]
for i, (t, d) in enumerate(A):
    x = 0.4 + i * 3.15
    box(ax, x, 1.75, 2.75, 1.85, fc='#eaf2fb', ec=BLUE)
    ax.text(x + 1.375, 3.0, t, ha='center', fontsize=9.4, fontweight='bold')
    ax.text(x + 1.375, 2.25, d, ha='center', fontsize=8.3, color='#333')
    if i < 2:
        arrow(ax, x + 2.78, 2.68, x + 3.12, 2.68, c=BLUE, ms=8)
ax.text(4.95, 0.95, '① 계대배양 (실험 1)', ha='center', fontsize=10, color=BLUE, fontweight='bold')
B = [('+ 동결 배지', 'FBS 90 %\nDMSO 10 %'), ('−80 °C', '24시간'), ('액체질소', '장기 보관')]
for i, (t, d) in enumerate(B):
    x = 10.4 + i * 3.15
    box(ax, x, 1.75, 2.75, 1.85, fc='#f4ecf7', ec=PUR)
    ax.text(x + 1.375, 3.05, t, ha='center', fontsize=9.4, fontweight='bold')
    ax.text(x + 1.375, 2.2, d, ha='center', va='center', fontsize=8.1, color='#333')
    if i < 2:
        arrow(ax, x + 2.78, 2.68, x + 3.12, 2.68, c=PUR, ms=8)
ax.text(15.1, 0.95, '② 동결 보존 (실험 2)', ha='center', fontsize=10, color=PUR, fontweight='bold')
ax.text(15.1, 0.3, '꺼내 녹이는 과정이 8회차의 세포 해동', ha='center', fontsize=8.4, color='#555')
save(fig, 'f_flow')


# ---------- 2. 증식 곡선과 계대 시점 (이론 개형) ----------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(9.6, 3.6), gridspec_kw={'width_ratios': [1.35, 1]})
t = np.linspace(0, 8, 400)
K, N0, r, lag = 100, 4, 1.25, 1.2
N = np.where(t < lag, N0, K / (1 + (K / N0 - 1) * np.exp(-r * (t - lag))))
a1.plot(t, N, color=BLUE, lw=2.2)
a1.axhspan(0, 80, color='#eaf2fb', zorder=0)
a1.axhline(80, color=BLUE, ls='--', lw=1)
a1.axhline(100, color=RED, ls=':', lw=1.2)
a1.text(0.15, 82.5, '80 % (ATCC 계대 권장선)', fontsize=8.3, color=BLUE)
a1.text(0.15, 102.5, '100 % 꽉 참 (confluent)', fontsize=8.3, color=RED)
a1.text(0.55, 10, '지연기', fontsize=8.6, ha='center')
a1.text(2.2, 52, '로그기\n(빠른 증식)', fontsize=8.6, ha='center')
a1.text(6.9, 92, '정체기', fontsize=8.6, ha='center')
tc = lag + np.log((K / 80 - 1) / (K / N0 - 1)) / -r
a1.annotate('여기서 나눠 심기', xy=(tc, 80), xytext=(5.4, 55), fontsize=8.6,
            arrowprops=dict(arrowstyle='-|>', color=INK, lw=1.2))
a1.set_xlim(0, 8); a1.set_ylim(0, 112)
a1.set_xlabel('배양 시간 (임의 단위)', fontsize=9); a1.set_ylabel('바닥을 덮은 정도 (%)', fontsize=9)
a1.set_title('(a) 부착 세포의 증식 곡선', fontsize=10)
a1.tick_params(labelsize=8)
a2.axis('off'); a2.set_xlim(0, 10); a2.set_ylim(0, 10)
a2.set_title('(b) 계대 번호 (판서)', fontsize=10)
for i, (lab, c) in enumerate([('P31', '#d6eaf8'), ('P32', '#aed6f1'), ('P33', '#85c1e9')]):
    x = 0.4 + i * 3.3
    box(a2, x, 5.6, 2.4, 1.6, fc=c, ec=BLUE)
    a2.text(x + 1.2, 6.4, lab, ha='center', va='center', fontsize=11, fontweight='bold')
    if i < 2:
        arrow(a2, x + 2.45, 6.4, x + 3.25, 6.4, c=BLUE, ms=9)
        a2.text(x + 2.85, 7.2, '계대', ha='center', fontsize=8)
arrow(a2, 0.6, 4.4, 9.3, 4.4, c=GRAY, lw=1.2, ms=10)
a2.text(5, 3.6, '번호가 커질수록 오래 키운 세포', ha='center', fontsize=8.8)
a2.text(5, 2.5, '형태·증식 속도·발현이 달라질 수 있어\n낮은 번호의 세포를 쓴다', ha='center', va='top', fontsize=8.4, color='#333')
fig.text(0.5, -0.03, '이론 개형이며 측정값이 아니다', ha='center', fontsize=8.3, color='#666')
fig.tight_layout()
save(fig, 'f_growth')


# ---------- 3. 트립신·EDTA로 세포를 떼는 원리 (개념도) ----------
fig, axs = plt.subplots(1, 4, figsize=(10.2, 3.4))
titles = ['(a) 붙어 있는 상태', '(b) PBS 세척', '(c) 트립신 + EDTA', '(d) 완전배지 추가']
notes = ['부착 단백질이\nCa$^{2+}$와 함께 결합', '혈청(트립신 억제제)과\nCa$^{2+}$·Mg$^{2+}$를 씻어 냄',
         '트립신: 부착 단백질 절단\nEDTA: Ca$^{2+}$ 붙잡기', '혈청이 트립신을 멈춤\n세포는 현탁액으로']
rng = np.random.default_rng(3)
for k, ax in enumerate(axs):
    ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis('off')
    ax.set_title(titles[k], fontsize=9.6)
    ax.add_patch(Rectangle((0.3, 1.8), 9.4, 0.5, fc='#d5d8dc', ec='none'))
    ax.text(5, 1.25, '플라스크 바닥', ha='center', fontsize=7.6, color='#555')
    liquid = ['#fadbd8', '#eaf2f8', '#fef9e7', '#fadbd8'][k]
    ax.add_patch(Rectangle((0.3, 2.3), 9.4, 4.6, fc=liquid, ec='none', alpha=0.7))
    for cx in (2.8, 7.2):
        if k < 2:
            ax.add_patch(Ellipse((cx, 3.35), 3.6, 1.6, fc=CELL, ec=INK, lw=1))
            for dx in (-1.1, 0, 1.1):
                ax.plot([cx + dx, cx + dx], [2.3, 2.6], color=GREEN, lw=2.2)
        elif k == 2:
            ax.add_patch(Ellipse((cx, 3.9), 2.2, 2.0, fc=CELL, ec=INK, lw=1))
            for dx in (-0.9, 0.2, 1.0):
                ax.plot([cx + dx, cx + dx + 0.15], [2.3, 2.5], color=GREEN, lw=2.2)
        else:
            ax.add_patch(Circle((cx, 5.0 + (0.5 if cx > 5 else 0)), 1.0, fc=CELL, ec=INK, lw=1))
    if k < 2:
        ax.plot([4.6, 5.4], [3.35, 3.35], color=PUR, lw=3)
    if k == 0:
        for _ in range(7):
            ax.add_patch(Circle((rng.uniform(1, 9), rng.uniform(4.7, 6.4)), 0.17, fc=ORG, ec='none'))
        ax.text(8.3, 6.55, 'Ca$^{2+}$', fontsize=7.4, color=ORG)
        ax.text(5, 4.3, '세포–세포', fontsize=7.2, ha='center', color=PUR)
    if k == 2:
        for (sx, sy) in [(1.2, 5.6), (4.9, 4.4), (8.6, 5.3), (5.6, 6.1)]:
            ax.text(sx, sy, '✂', fontsize=11, ha='center', color=RED)
        for (sx, sy) in [(2.0, 6.3), (7.8, 6.3)]:
            ax.add_patch(Circle((sx, sy), 0.17, fc=ORG, ec='none'))
            ax.add_patch(Circle((sx, sy), 0.42, fc='none', ec=BLUE, lw=1.2))
    if k == 3:
        for (sx, sy) in [(0.9, 6.2), (1.2, 3.0), (4.6, 6.3), (5.0, 3.4), (5.3, 4.9), (8.9, 3.2), (9.1, 6.1), (3.4, 6.5), (6.5, 3.0)]:
            ax.add_patch(Circle((sx, sy), 0.13, fc='#a93226', ec='none'))
    ax.text(5, 8.6, notes[k], ha='center', va='center', fontsize=8.1)
fig.text(0.5, 0.0, '초록 = 바닥 쪽 부착(세포–기질), 보라 = 세포 사이 부착, 주황 = Ca$^{2+}$, 파란 고리 = EDTA가 붙잡은 Ca$^{2+}$, 붉은 점 = 혈청 속 억제 단백질 (개념도)',
         ha='center', fontsize=7.6, color='#555')
fig.tight_layout(rect=(0, 0.04, 1, 1))
save(fig, 'f_trypsin')


# ---------- 4. rpm과 상대 원심력(× g) ----------
fig, ax = plt.subplots(figsize=(7.6, 3.9))
r = np.linspace(5, 20, 200)
for rpm, c, lw in [(1000, GRAY, 1.2), (1300, BLUE, 2.4), (1600, GRAY, 1.2)]:
    g = 1.118e-5 * r * rpm ** 2
    ax.plot(r, g, color=c, lw=lw)
    ax.text(20.2, g[-1], f'{rpm} rpm', va='center', fontsize=8.6, color=c, fontweight='bold' if rpm == 1300 else None)
ax.axhspan(100, 300, color='#d5f5e3', zorder=0)
ax.text(22.3, 108, '권장 100~300 × g (Sigma 프로토콜)', fontsize=8.4, color=GREEN, va='bottom', ha='right')
for rr in (10, 15):
    gg = 1.118e-5 * rr * 1300 ** 2
    ax.plot(rr, gg, 'o', color=BLUE)
    ax.annotate(f'r = {rr} cm → {gg:.0f} × g', xy=(rr, gg), xytext=(rr - 5.2 if rr == 15 else rr + 0.8, gg + 95 if rr == 15 else gg - 60), fontsize=8.4,
                arrowprops=dict(arrowstyle='-', color=BLUE, lw=0.8))
ax.set_xlim(5, 22.5); ax.set_ylim(0, 640)
ax.set_xlabel('회전 반경 r (cm)', fontsize=9); ax.set_ylabel('상대 원심력 RCF (× g)', fontsize=9)
ax.set_title('RCF = 1.118 × 10$^{-5}$ × r × rpm$^2$', fontsize=10)
ax.tick_params(labelsize=8)
ax.text(13.6, 25, '같은 rpm이라도 반경이 크면 힘이 커진다', fontsize=8.3, color='#444', ha='center')
save(fig, 'f_rcf')


# ---------- 5. 동결 온도 경로 (이론 개형) ----------
fig, (b1, b2) = plt.subplots(1, 2, figsize=(9.8, 3.8), gridspec_kw={'width_ratios': [1.1, 1]})
tm = np.linspace(0, 150, 300)
slow = np.maximum(4 - 1.0 * tm, -80)
b1.plot(tm, slow, color=BLUE, lw=2.3, label='약 −1 °C/분 (냉각 용기, −80 °C 냉동고)')
fast = np.maximum(4 - 25 * tm, -196)
b1.plot(tm[:40], fast[:40], color=RED, lw=1.6, ls='--', label='급랭 (예: 바로 액체질소)')
b1.axhline(0, color=GRAY, lw=0.8)
b1.text(148, -2, '0 °C', fontsize=7.8, ha='right', va='top', color='#555')
b1.annotate('약 84분 뒤 −80 °C 도달', xy=(84, -80), xytext=(78, -40), fontsize=8.4,
            arrowprops=dict(arrowstyle='-|>', color=INK, lw=1))
b1.set_xlim(0, 150); b1.set_ylim(-205, 15)
b1.set_xlabel('시간 (분)', fontsize=9); b1.set_ylabel('온도 (°C)', fontsize=9)
b1.set_title('(a) 처음 몇 시간: 천천히 얼리기', fontsize=10)
b1.legend(fontsize=7.6, loc='lower right'); b1.tick_params(labelsize=8)
b1.text(14, 5, '시작: +4 °C 차가운 동결 배지', fontsize=7.8, color='#555', va='bottom')
b2.set_xlim(0, 30); b2.set_ylim(-205, 15)
th = [0, 1.4, 24, 24.3, 30]
tv = [4, -80, -80, -185, -185]
b2.plot(th, tv, color=PUR, lw=2.3)
b2.axhline(-130, color=GREEN, ls='--', lw=1.1)
b2.text(3, -126, '−130 °C 아래: 장기 안정 보관 기준', fontsize=7.9, color=GREEN, ha='left')
b2.axhline(-196, color=GRAY, ls=':', lw=1)
b2.text(3, -193, '액체질소 끓는점 −196 °C', fontsize=7.8, color='#555', ha='left', va='bottom')
b2.text(12, -74, '−80 °C에서 24시간 (판서)', fontsize=8.4, ha='center')
b2.annotate('액체질소 탱크로 옮김\n(판서 −185 °C)', xy=(24.2, -150), xytext=(10.5, -170), fontsize=8.4,
            arrowprops=dict(arrowstyle='-|>', color=INK, lw=1))
b2.set_xlabel('시간 (시간)', fontsize=9)
b2.set_title('(b) 하루 단위: 단계적 보관', fontsize=10)
b2.tick_params(labelsize=8)
fig.text(0.5, -0.03, '이론 개형이며 측정값이 아니다', ha='center', fontsize=8.3, color='#666')
fig.tight_layout()
save(fig, 'f_cool')
print('ok')
