"""문서의 ```python run 블록이 쓰는 그림 함수. matplotlib·pandas·numpy만 쓴다(사이트 빌드 환경과 같다).
색, 글꼴, 테마는 사이트 빌더(research-site-kit)가 정한 matplotlib 기본값을 그대로 따른다.
문서에서 쓰기: import sys; sys.path.insert(0, '../analysis'); from figures import bunt_chart"""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


def ink():
    return plt.rcParams['text.color']


def bunt_chart(fine, tier, col, scale, ylabel, title):
    """번트 손익 선 그림. fine: bunt-by-ops-fine.csv, tier: bunt-by-ops.csv.
    선은 0.05 간격, 점은 표의 다섯 단계, ◆는 환경 평균 타자 OPS, 점선 0보다 위면 번트가 낫다."""
    fig, ax = plt.subplots()
    for env, g in fine.groupby('env', sort=False):
        line, = ax.plot(g.ops, g[col] * scale, label=env)
        t = tier[tier.env == env]
        ax.plot(t.ops, t[col] * scale, 'o', color=line.get_color(), markersize=4)
        avg = g.env_ops.iloc[0]
        ax.plot(avg, np.interp(avg, g.ops, g[col]) * scale, 'D', color=line.get_color(), markersize=8,
                markeredgecolor=ink(), markeredgewidth=1)
    ax.axhline(0, color=ink(), linewidth=1.2, linestyle='--')
    ax.set(xlabel='현재 타자 OPS', ylabel=ylabel, title=title)
    handles, labels = ax.get_legend_handles_labels()
    handles.append(Line2D([], [], marker='D', linestyle='', color=plt.rcParams['axes.edgecolor'], markersize=7))
    ax.legend(handles, labels + ['환경 평균 타자 OPS'])
    plt.show()


def interval_chart(labels, est, lo, hi, xlabel, title, ref=None, height=None):
    """항목마다 점(추정값)과 가로 막대(신뢰구간). ref를 주면 그 값에 점선을 긋는다."""
    n = len(labels)
    fig, ax = plt.subplots(figsize=(7, height or 0.32 * n + 1.2))
    y = np.arange(n)[::-1]
    color = plt.rcParams['axes.prop_cycle'].by_key()['color'][0]
    ax.hlines(y, lo, hi, color=color, linewidth=2.5, alpha=0.45)
    ax.plot(est, y, 'o', color=color, markersize=6)
    if ref is not None:
        ax.axvline(ref, color=ink(), linewidth=1, linestyle='--')
    ax.set_yticks(y, labels)
    ax.grid(axis='y', visible=False)
    ax.set(xlabel=xlabel, title=title)
    plt.show()
