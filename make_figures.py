"""Extra figures for the write-up (normal vs long cycles, weekly pace vs HRV and HR).

Usage: python make_figures.py <data dir> <image dir>
"""
import os
import sys

import numpy as np
import pandas as pd
import plotly.graph_objects as go
import statsmodels.api as sm
from plotly.subplots import make_subplots
from scipy import stats

DATA, IMG = sys.argv[1:3]
BASE_START, RACE = pd.Timestamp("2025-08-25"), pd.Timestamp("2026-05-24")
S1, S2 = "#2a78d6", "#eb6834"
INK, INK2, MUTED, GRID, AXIS = "#0b0b0b", "#52514e", "#898781", "#e1e0d9", "#c3c2b7"
DIV = [[0, "#c0392b"], [0.25, "#ec835a"], [0.5, "#f0efec"], [0.75, "#5598e7"], [1, "#184f95"]]
LONG_DAYS = 35

d = pd.read_parquet(f"{DATA}/daily.parquet")
r = pd.read_parquet(f"{DATA}/runs.parquet")
d["date"] = pd.to_datetime(d["date"])
r["date"] = pd.to_datetime(r["date"])
r["week"] = pd.to_datetime(r["week"])


def style(fig, height):
    fig.update_layout(
        height=height, template="simple_white", paper_bgcolor="#fcfcfb", plot_bgcolor="#fcfcfb",
        font=dict(family='system-ui, -apple-system, "Segoe UI", sans-serif', size=13, color=INK2),
        margin=dict(l=60, r=20, t=40, b=50), legend=dict(orientation="h", y=1.08, x=0))
    fig.update_xaxes(showgrid=False, linecolor=AXIS, tickcolor=AXIS, tickfont=dict(color=MUTED))
    fig.update_yaxes(showgrid=True, gridcolor=GRID, linecolor=AXIS, tickcolor=AXIS,
                     tickfont=dict(color=MUTED), zeroline=False)


def save(fig, name):
    os.makedirs(IMG, exist_ok=True)
    fig.write_image(f"{IMG}/{name}.png", width=1000, height=fig.layout.height, scale=2)


def rgba(hex_colour, a):
    h = hex_colour.lstrip("#")
    return f"rgba({int(h[0:2], 16)},{int(h[2:4], 16)},{int(h[4:6], 16)},{a})"


# --- Normal vs long cycles -------------------------------------------------
# Each cycle's HRV is centred on its own mean, smoothed with a 5-day mean, then averaged across
# cycles in each group (mean +/- 95% CI, t distribution, days with at least 3 cycles).
cyc = d.dropna(subset=["cycle_len", "hrv"]).copy()
cyc["rel"] = cyc.hrv - cyc.groupby("cycle_id").hrv.transform("mean")
cyc["smooth"] = cyc.groupby("cycle_id").rel.transform(lambda s: s.rolling(5, center=True, min_periods=3).mean())
cyc["long"] = cyc.cycle_len > LONG_DAYS
n_long, n_norm = cyc[cyc.long].cycle_id.nunique(), cyc[~cyc.long].cycle_id.nunique()


def band(day_col, lo, hi):
    out = {}
    for is_long, g in cyc.groupby("long"):
        p = g[(g[day_col] >= lo) & (g[day_col] <= hi)].pivot_table(index=day_col, columns="cycle_id", values="smooth")
        p = p[p.count(axis=1) >= 3]
        m = p.mean(axis=1)
        se = p.std(axis=1, ddof=1) / np.sqrt(p.count(axis=1))
        t = stats.t.ppf(0.975, p.count(axis=1) - 1)
        out[is_long] = (m, m - t * se, m + t * se)
    return out


fig = make_subplots(rows=1, cols=2, shared_yaxes=True, horizontal_spacing=0.04,
                    subplot_titles=("Lined up on period start", "Lined up on the next period"))
for col, (day_col, lo, hi) in enumerate([("cycle_day", 1, 45), ("days_to_next_period", -45, -1)], start=1):
    for is_long, (m, ci_lo, ci_hi) in band(day_col, lo, hi).items():
        colour = S2 if is_long else S1
        label = f"Long cycles (>{LONG_DAYS} d), {n_long} cycles" if is_long else f"Normal cycles (≤{LONG_DAYS} d), {n_norm} cycles"
        fig.add_trace(go.Scatter(x=list(m.index) + list(m.index[::-1]), y=list(ci_hi) + list(ci_lo[::-1]),
                                 fill="toself", fillcolor=rgba(colour, 0.15), line_width=0, hoverinfo="skip",
                                 showlegend=False), row=1, col=col)
        fig.add_trace(go.Scatter(x=m.index, y=m, mode="lines", line=dict(color=colour, width=2.5), name=label,
                                 showlegend=(col == 1)), row=1, col=col)
fig.add_vline(x=-14, line=dict(color=MUTED, width=1, dash="dot"), row=1, col=2,
              annotation_text="Estimated ovulation", annotation_font=dict(size=11, color=MUTED))
fig.update_xaxes(title_text="Day of cycle (1 = first day of period)", row=1, col=1)
fig.update_xaxes(title_text="Days before next period", row=1, col=2)
fig.update_yaxes(title_text="HRV vs the cycle's own mean (ms)", range=[-25, 25], row=1, col=1)
style(fig, 450)
fig.update_layout(margin=dict(l=60, r=20, t=40, b=110), legend=dict(orientation="h", y=-0.25, x=0))
save(fig, "normal-vs-long-cycles")
print(f"cycles: {n_norm} normal, {n_long} long")

# --- Weekly pace, HR and HRV (z-scores) -------------------------------------
rt = r[(r.activityType == "running") & (~r.is_race) & (r.date >= BASE_START) & (r.date < RACE) & (~r.is_long_run)]
wk = rt.groupby("week").agg(pace=("pace_min_km", "mean"), hr=("avg_hr", "mean"), n=("pace_min_km", "size"))
wk = wk[wk.n >= 2]
wk = wk.join(d.assign(week=d.date.dt.to_period("W-SUN").dt.start_time).groupby("week").hrv.mean()).dropna()
z = (wk[["pace", "hr", "hrv"]] - wk[["pace", "hr", "hrv"]].mean()) / wk[["pace", "hr", "hrv"]].std()
z["speed"] = -z.pace  # higher = faster

fit = sm.OLS(z.pace, sm.add_constant(z[["hrv", "hr"]])).fit(cov_type="HAC", cov_kwds={"maxlags": 4})
print(f"weeks: {len(z)}  beta_hrv = {fit.params['hrv']:+.2f} (HAC p = {fit.pvalues['hrv']:.3f}), R2 = {fit.rsquared:.2f}")
rho, p = stats.spearmanr(z.hrv, z.speed)
print(f"spearman hrv vs speed: {rho:+.2f} (p = {p:.3f})")

fig = go.Figure()
fig.add_trace(go.Scatter(x=z.index, y=z.hrv, mode="lines+markers", name="HRV (weekly mean)",
                         line=dict(color=S1, width=2.5), marker=dict(size=5)))
fig.add_trace(go.Scatter(x=z.index, y=z.speed, mode="lines+markers", name="Pace (faster is up)",
                         line=dict(color=S2, width=2.5), marker=dict(size=5)))
fig.add_vline(x=RACE, line=dict(color=MUTED, width=1, dash="dot"))
fig.update_yaxes(title_text="SDs from the training mean")
style(fig, 380)
save(fig, "weekly-pace-hrv")

fig = go.Figure(go.Scatter(
    x=z.hr, y=z.speed, mode="markers",
    marker=dict(size=11, color=z.hrv, colorscale=DIV, cmid=0, line=dict(color=AXIS, width=1),
                colorbar=dict(title="HRV (SDs)", thickness=12, len=0.8)),
    hovertemplate="HR %{x:+.1f} SD<br>pace %{y:+.1f} SD<extra></extra>"))
xs = np.linspace(z.hr.min(), z.hr.max(), 20)
line = sm.OLS(z.speed, sm.add_constant(z.hr)).fit()
fig.add_trace(go.Scatter(x=xs, y=line.params["const"] + line.params["hr"] * xs, mode="lines",
                         line=dict(color=MUTED, width=1.5, dash="dash"), showlegend=False, hoverinfo="skip"))
fig.update_xaxes(title_text="Weekly mean run HR (SDs, higher = harder)")
fig.update_yaxes(title_text="Weekly mean pace (SDs, higher = faster)")
style(fig, 420)
fig.update_layout(showlegend=False)
save(fig, "weekly-hr-pace-hrv")
