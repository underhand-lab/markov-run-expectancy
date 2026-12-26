"""통계 도우미: 부트스트랩 신뢰구간, 상관과 그 신뢰구간·순열 검정, 여러 번 비교할 때의 보정(Holm).
numpy만 쓴다. 난수는 시드를 고정한 numpy Generator(PCG64)라 같은 입력이면 같은 결과가 나온다."""
import numpy as np

SEED = 20261226


def rng(seed=SEED):
    return np.random.default_rng(seed)


def percentile_ci(samples, level=0.95):
    """부트스트랩 표본의 백분위 구간"""
    a = (1 - level) / 2
    return tuple(np.quantile(np.asarray(samples), [a, 1 - a]))


def rankdata(x):
    """평균 순위(동점은 평균)"""
    x = np.asarray(x, dtype=float)
    order = x.argsort()
    r = np.empty(len(x))
    r[order] = np.arange(1, len(x) + 1)
    for v in np.unique(x):
        m = x == v
        if m.sum() > 1:
            r[m] = r[m].mean()
    return r


def corr(x, y, method='pearson'):
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    if method == 'spearman':
        x, y = rankdata(x), rankdata(y)
    return float(np.corrcoef(x, y)[0, 1])


def corr_test(x, y, method='pearson', n_boot=5000, n_perm=20000, level=0.95, seed=SEED):
    """상관계수, 부트스트랩 백분위 신뢰구간(관측 단위를 복원추출), 양측 순열 검정 p값.
    표본이 작으면(구단 10개) 구간이 넓고, 복원추출에서 값이 모두 같은 표본은 건너뛴다."""
    x, y = np.asarray(x, dtype=float), np.asarray(y, dtype=float)
    g = rng(seed)
    r = corr(x, y, method)
    boots = []
    for _ in range(n_boot):
        i = g.integers(0, len(x), len(x))
        if np.ptp(x[i]) == 0 or np.ptp(y[i]) == 0:
            continue
        boots.append(corr(x[i], y[i], method))
    perm = np.array([corr(x, g.permutation(y), method) for _ in range(n_perm)])
    p = (np.sum(np.abs(perm) >= abs(r) - 1e-12) + 1) / (n_perm + 1)
    lo, hi = percentile_ci(boots, level)
    return {'r': r, 'lo': lo, 'hi': hi, 'p': float(p), 'n': len(x)}


def holm(pvals):
    """Holm 보정 p값(여러 번 비교할 때). 입력 순서대로 돌려준다."""
    p = np.asarray(pvals, dtype=float)
    m = len(p)
    order = p.argsort()
    adj = np.empty(m)
    running = 0.0
    for k, i in enumerate(order):
        running = max(running, min(1.0, (m - k) * p[i]))
        adj[i] = running
    return adj


def resample_counts(probs, n, g):
    """확률 벡터와 시행 수로 다항 분포 표본을 뽑아 비율로 돌려준다(선수의 타석 결과를 다시 뽑을 때).
    g.multinomial은 운영체제·CPU에 따라 표본이 달라질 수 있어(numpy는 균등 분포 밖의 분포에 대해 플랫폼 간 같은 값을
    보장하지 않는다. macOS arm64와 Linux x86-64에서 실제로 달랐다), 시행마다 균등 난수를 누적 확률에 대어 센다."""
    n = int(round(n))
    cum = np.cumsum(probs)
    k = np.minimum(np.searchsorted(cum / cum[-1], g.random(n), side='right'), len(probs) - 1)
    return np.bincount(k, minlength=len(probs)) / n
