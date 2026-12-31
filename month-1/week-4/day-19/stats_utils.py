def mean(x):
    return sum(x) / len(x)

def median(x):
    s = sorted(x)
    n = len(s)
    m = n // 2
    return (s[m - 1] + s[m]) / 2 if n % 2 == 0 else s[m]

def mode(x):
    c = {}
    for v in x:
        c[v] = c.get(v, 0) + 1
    mx = max(c.values())
    return min(k for k, v in c.items() if v == mx)

def data_range(x):
    return max(x) - min(x)

def variance(x):
    mu = mean(x)
    return sum((v - mu) ** 2 for v in x) / (len(x) - 1)

def std(x):
    return variance(x) ** 0.5

def pct(x, p):
    s = sorted(x)
    k = (len(s) - 1) * p
    i = int(k)
    return s[i] + (k - i) * (s[i + 1] - s[i])

def iqr(x):
    return pct(x, 0.75) - pct(x, 0.25)

def cv(x):
    return std(x) / mean(x)

def skew(x):
    n = len(x)
    mu, sd = mean(x), std(x)
    return (n / ((n - 1) * (n - 2))) * sum(((v - mu) / sd) ** 3 for v in x)

def kurt(x):
    n = len(x)
    mu, sd = mean(x), std(x)
    t1 = (n * (n + 1)) / ((n - 1) * (n - 2) * (n - 3)) * sum(((v - mu) / sd) ** 4 for v in x)
    t2 = (3 * (n - 1) ** 2) / ((n - 2) * (n - 3))
    return t1 - t2
