# Analysing my Garmin sleep and training data

**Sleep, HRV, menstrual cycle and marathon training. A single-subject study.**

Garmin Connect export and Clover period tracker, May 2025 to September 2026. [Interactive version](portfolio/sleep-study.html) (download and open in a browser).

**Abstract.** I wanted to know how my sleep, overnight heart rate variability (HRV), stress, marathon training and menstrual cycle affect each other. I used my raw Garmin data and self-tracked cycles to look for correlations between them, and to test which way the HRV and cycle link runs.

## Key findings

1. **The data fit the cycle driving the HRV dip, not the other way round.** HRV is highest in the follicular phase (65.8 ms) and lowest in the luteal phase (57.4 ms; Mann–Whitney p < 0.001). Against my own baseline, HRV falls about 6–8 ms in the 5 days before a period and recovers by day 4–5. Overnight resting HR mirrors this and rises about 3–4 bpm. The dip repeats in most cycles whatever their length. Follicular-phase HRV and stress do not predict a longer cycle (ρ = −0.09 and +0.07, n = 14 cycles), so the data fit "cycle → low HRV" better than "low HRV → delayed period". With 14 cycles, a small effect in the other direction can't be ruled out.
2. **Low-HRV nights are short, shallow nights.** On nights below my Garmin HRV baseline I slept about 55 min less (6.5 h vs 7.4 h), got less REM, and my overnight resting HR was 9 bpm higher. Across all nights HRV tracks sleep quality (ρ = 0.61) far more than sleep length (ρ = 0.18). Later bedtimes go with lower HRV (ρ = −0.21).
3. **Stress takes REM and total sleep, not deep sleep.** After the most stressed fifth of days I sleep about 65 min less than after the calmest fifth, and REM alone accounts for 38 min of that. Deep sleep barely changes.
4. **Bedtime and daytime stress matter most for sleep. Exercise barely matters.** Later bedtimes go with shorter nights (ρ = −0.55) and lower sleep scores (ρ = −0.39). A more stressful previous day does the same (ρ = −0.25 and −0.40). Exercise amount, steps and weekends have almost no effect (|ρ| < 0.1). Evening runs (17:00–20:59) brought my bedtime about 30 min earlier.
5. **Marathon block.** Running HR dropped about 9 bpm while weekly volume tripled to about 60 km. Easy pace also slowed slightly, probably because of the higher mileage and managing recovery. Most of the HR drop therefore reflects easier running, not a large efficiency gain.
6. **HRV, not sleep, tracked my training performance.** Weekly HRV was the best correlate of pace excluding the long run (ρ = −0.35, p = 0.027, where negative means faster). When HRV and sleep were tested together, sleep score and sleep hours added nothing once HRV was included. A mediation analysis across 202 runs and 51 weeks found that essentially none of HRV's link with pace or running efficiency goes through sleep. Low-HRV nights are worse nights, but the worse sleep itself didn't slow me down. Even after my worst 10% of nights (6 h or less, or a sleep score of 70 or less) my runs were normal.
7. **Resting HR rose during the block even as running HR fell.** Overnight resting HR went from 63.3 bpm (base build) to 66.1 bpm (block) and HRV fell from 64.2 to 55.8 ms. The strain peaked around the taper and race.
8. **My long cycles look like late ovulation.** In long cycles HRV rises on the usual schedule around day 15 and stays higher for longer. It then drops about twice as deep in the 14 days before the period, following the same structure as normal cycles (Figure 11). Nothing in my Garmin data reliably separates long cycles from normal ones, and 13 of my 32 logged cycles were longer than 35 days.
9. **Tonight's HRV and sleep score are partly predictable from today.** On held-out nights a regression on information available the day before explains 44% of the variance in HRV and 42% in sleep score.

## 1. Introduction

My overnight HRV varies a lot across the month, and low-HRV nights often coincide with poor sleep. These changes appear linked to the menstrual cycle, but the direction is unclear. Does the cycle lower HRV, or does a stretch of low HRV (stress, training load, poor sleep) delay the cycle? Resting heart rate also fluctuates noticeably.

I started this study while training for a marathon with a heavy workload. Some bad nights and bad runs seemed to line up with my period, and I wanted to find out whether that was real.

The study uses my own wearable data to do six things.

- Describe how my sleep changed over time.
- Test how HRV, sleep and stress vary across the menstrual cycle.
- Test the direction of the HRV and cycle link.
- Look at how heart rate and pace changed through marathon training, and whether sleep or HRV explain good and bad weeks.
- Test whether sleep or HRV matters more for running.
- Build a simple model to predict the next night's sleep quality and HRV.

## 2. Methods

- **Data.** Garmin Connect GDPR export. This covers nightly sleep (stages, sleep score, sleep stress, respiration), overnight HRV and resting HR from the Health Status feature, daily summaries (stress, Body Battery, steps), and 203 runs. HRV for May to September 2025 is missing from Health Status, so I recovered it from the watch's raw FIT files (`hrv_status_summary` messages, which match Health Status on 99.7% of overlapping nights). Period dates come from the Clover app (14 completed cycles in the study window).
- **Processing.** Raw JSON is parsed and joined in Apache Spark (PySpark) into one row per day and one row per run. Garmin dates sleep by the wake-up morning, so the previous day's stress and training are joined as predictors of each night. Statistics use pandas, SciPy and statsmodels.
- **Statistics.** I used Spearman rank correlations (robust to outliers and non-linearity) with Fisher-z 95% CIs, and Kruskal–Wallis and Mann–Whitney tests for group differences. The predictive model is OLS with Newey–West errors, evaluated on the last 25% of nights as a hold-out set. Nightly data are autocorrelated, so p-values for daily correlations are optimistic. I treat ρ and its CI as the main result. To separate sleep from HRV I used mediation analysis (HRV → sleep → performance) with bootstrapped 95% CIs.
- **Cycle phases.** Menstrual is the logged bleeding days. Ovulation is estimated as 14 days before the next period. Ovulatory is the 3 days around ovulation. Follicular runs from the end of the period to the day before the ovulatory window. Luteal runs from the end of the ovulatory window to the day before the next period.
- **Detrending.** HRV and resting HR drift with fitness and season. For cycle analyses each night is expressed as a deviation from a centred 35-day rolling median, so only within-month variation is left.
- **Training.** Base build ran from 25 Aug 2025 to 15 Mar 2026. The 10-week block ran from 15 Mar to 24 May 2026 (race day). The long run is the longest run of each week if it is at least 10 km. Running efficiency is speed (m/min) divided by average HR.
- **Exercise.** Exercise is the moving time of all recorded Garmin activities on the day before each night. Runs are grouped by start time (morning before 12:00, afternoon 12:00–16:59, evening 17:00–20:59, late 21:00 onwards) and compared with nights after no run.
- **Cycle length.** A long cycle is one longer than 35 days.

## 3. Sleep since getting the Garmin

![Figure 1](portfolio/images/figure-01.png)

*Figure 1. Total sleep time per night (light dots) and centred 14-day rolling mean. Grey bands mark the marathon base build and 10-week block. The dotted line is race day.*

I had exams in May and was very stressed and tired, and the data show a visible dip around then. I'm not sure what happened in July 2025.

I wanted to compare my sleep when HRV was low and when it was high. Nights below Garmin's personal baseline range came with about 55 minutes less sleep, a higher resting HR and less REM.

| Metric | Low-HRV nights | Other nights | Mann–Whitney p | n (low / other) |
|:--|--:|--:|:--|:--|
| Total sleep (h) | 6.48 | 7.39 | 0.018 | 20 / 469 |
| Sleep score | 62.4 | 80.2 | < 0.001 | 20 / 469 |
| Deep (h) | 1.20 | 1.28 | 0.215 | 20 / 469 |
| REM (h) | 1.05 | 1.37 | 0.039 | 20 / 469 |
| Awake (h) | 0.16 | 0.16 | 0.959 | 20 / 469 |
| Resting HR overnight | 72.9 | 63.9 | < 0.001 | 20 / 339 |

![Figure 2](portfolio/images/figure-02.png)

*Figure 2. Monthly mean sleep architecture (hours per night by stage). Months with fewer than 10 recorded nights are excluded.*

Nothing stands out in Figure 2.

Exercise barely affected my sleep. On days after more exercise I slept the same amount (ρ = 0.00, 489 nights), with slightly more light sleep (ρ = +0.11) and awake time (ρ = +0.14) and slightly less REM (ρ = −0.13). At the monthly level nothing was significant (17 months).

When I ran mattered more than how much. After evening runs (17:00–20:59) I went to bed about 30 min earlier than on rest days (p = 0.003) and slept just as well. Late runs after 21:00 and harder evening runs (higher average HR) made no measurable difference. So I can keep running late in the evening.

| Run started | Nights | Total | Light | Deep | REM | HRV | Score | Bedtime | Wake-up |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| No run | 296 | 7.32 h | 4.64 | 1.30 | 1.38 | 60 | 80 | 00:24 | 07:52 |
| Morning (before 12:00) | 63 | 7.15 h | 4.63 | 1.22 | 1.30 | 61 | 78 | 00:41 | 08:03 |
| Afternoon (12:00–16:59) | 57 | 7.57 h | 5.05* | 1.23 | 1.29 | 56* | 78 | 00:11 | 07:57 |
| Evening (17:00–20:59) | 55 | 7.53 h | 4.99* | 1.27 | 1.28 | 63 | 81 | 23:52* | 07:35 |
| Late (21:00 onwards) | 18 | 7.37 h | 4.50 | 1.33 | 1.54 | 58 | 82 | 00:42 | 08:11 |

*Sleep on the night after each kind of run day. An asterisk means significantly different from no-run nights (Mann–Whitney p < 0.05).*

![Figure 3](portfolio/images/figure-03.png)

*Figure 3. Mean sleep stages by the weekday on which the night begins. Whiskers are ±1 SD of total sleep across nights.*

Weekday means ranged between 7.1 and 7.6 h, while night-to-night variation is about ±1.2 h. Weekday has little effect on my sleep.

## 4. Sleep and HRV

![Figure 4](portfolio/images/figure-05.png)

*Figure 4. Spearman correlation between overnight HRV and each sleep metric from the same night. Whiskers are 95% CIs (Fisher z).*

This graph is partly circular, because each of these factors feeds into sleep score. It still shows how each one relates to my sleep. Deep sleep hours don't change with HRV. Deep sleep as a percentage only drops slightly, because high-HRV nights have more REM and more total sleep. Bedtime explains more. Later nights go with lower HRV and with less light sleep (ρ = −0.44) and deep sleep (ρ = −0.22), because they are shorter. Sleep stress looks like the biggest factor, but Garmin derives it from HRV, so most of that link is built in.

## 5. Menstrual cycle, HRV and sleep

![Figure 5](portfolio/images/figure-06.png)

*Figure 5. Overnight HRV per night (light dots) and 7-day mean, with period start dates overlaid.*

This is my favourite graph and the reason I started the project. HRV rises towards the middle of my cycle, around ovulation, and declines clearly through the luteal phase.

![Figure 6](portfolio/images/figure-07.png)

*Figure 6. Overnight HRV relative to my 35-day rolling median, by cycle phase. Zero is a typical night for that time of year. Box is the IQR, solid line the median, dashed line the mean.*

Figure 6 shows each phase in more detail. Phases come from my Clover dates, with ovulation placed 14 days before the next period. The luteal phase is always 13 days, while the follicular phase is about 10 days for my typical 33-day cycle, which is why luteal has the most data points. Each dot is one night, and the x axis is jittered so the dots don't overlap.

Several of the differences between phases are statistically significant, including HRV and sleep score.

| Metric | Menstrual | Follicular | Ovulatory | Luteal | Kruskal–Wallis p |
|:--|--:|--:|--:|--:|:--|
| HRV (detrended, ms) | −1.17 | 3.89 | 2.52 | −3.05 | < 0.001 |
| HRV (raw, ms) | 59.38 | 65.80 | 62.65 | 57.40 | < 0.001 |
| Overnight RHR (detrended, bpm) | 0.61 | −1.19 | −0.09 | 1.65 | < 0.001 |
| Sleep score | 79.12 | 82.07 | 80.97 | 76.82 | < 0.001 |
| Total sleep (h) | 7.39 | 7.44 | 7.30 | 7.27 | 0.378 |
| REM sleep % | 17.48 | 19.93 | 19.59 | 16.62 | < 0.001 |
| Sleep stress | 16.06 | 14.59 | 15.77 | 18.01 | < 0.001 |
| Daytime stress | 40.23 | 39.11 | 39.10 | 42.18 | 0.024 |

![Figure 7](portfolio/images/figure-08.png)

*Figure 7. HRV and overnight resting HR aligned to period start (mean ± 95% CI across cycles). Negative days are days before the period. The orange line is the first day of bleeding.*

Figure 7 is a zoomed-in average of the same pattern.

![Figure 8](portfolio/images/figure-09.png)

*Figure 8. One row per completed cycle, lined up on the next period. Blue is HRV above my 35-day baseline and red is below. The red band to the right of the dotted line (last 5 days or so) repeats in most cycles, whatever their length.*

Figure 8 shows how red it gets before my period. The band repeats in most cycles whatever their length, which points to the cycle driving HRV.

### Which way round? Cycle to HRV, or HRV to delayed period

If the cycle drives HRV, HRV should follow the same within-cycle pattern every month regardless of cycle length (Figures 7 and 8). If low HRV (stress, load) delays the period, it would have to act before ovulation, because a late period almost always means late ovulation and the luteal phase is fairly fixed. Follicular-phase HRV and stress should therefore predict cycle length. They don't, so the data fit the cycle driving HRV and not the reverse.

![Figure 9](portfolio/images/figure-10.png)

*Figure 9. Each dot is one completed cycle (cycles with at least 5 HRV nights in the first half). If low HRV or high stress before ovulation delays ovulation, lower HRV or higher stress should go with longer cycles. The dashed line is the least-squares fit.*

There is a minor correlation between stress and cycle length, but it is not statistically significant. With 14 cycles the test has low power, so a null result here is not evidence of no effect.

### HRV and hormones

![Figure 10](portfolio/images/hrv-hormones.png)

*Figure 10. My overnight HRV (7-day mean) with estrogen and progesterone curves estimated from my own cycle dates. Hormones were not measured.*

Ovulation is placed 14 days before each period, with standard hormone shapes fitted around it. In normal cycles my HRV peaks just before or with the estimated estrogen peak and falls as progesterone rises after ovulation, as expected if the cycle drives HRV. In long cycles HRV rises around day 15, weeks before the estimated ovulation, then stays flat until it falls in the last 2 weeks. That fits an early estrogen rise that didn't lead to ovulation, followed by late ovulation, and not an error in the 14-day estimate. Hormones were not measured, so this can't be confirmed.

My HRV is highest while estrogen rises (about 5–9 ms above baseline, 23 to 17 days before my period) and drops sharply as estrogen peaks around ovulation. It sits near baseline around the progesterone peak. The deepest dip (7–8 ms below baseline) comes in the last 5 days, when both hormones fall. This matches prior research, which finds lower HRV in the luteal phase than in the follicular phase (Schmalenberger et al., 2019). There is also no known way for an HRV drop to trigger ovulation.

### Long vs normal cycles

![Figure 11](portfolio/images/normal-vs-long-cycles.png)

*Figure 11. HRV for normal cycles (35 days or fewer, 9 cycles) and long cycles (over 35 days, 5 cycles), relative to each cycle's own mean and lined up on period start (left) and on the next period (right). Lines are 5-day averages and bands are 95% CIs.*

In both groups HRV peaks around day 14–15. In normal cycles it then falls, while in long cycles it stays higher until about day 25. Lined up on the next period, both groups start to drop about 14 days before the period, where the 14-day rule places ovulation. The drop is roughly twice as deep in long cycles (last 5 days, median −19.5 vs −9 ms below follicular HRV). This fits late ovulation. The follicular phase stretches out, while the post-ovulation drop arrives on the usual schedule. With 5 long cycles none of these differences are statistically reliable (p = 0.15), but the pattern is consistent.

| Cycles | Nights | Low HRV (< 53 ms) | Normal | High HRV (> 70 ms) |
|:--|--:|--:|--:|--:|
| Normal (9) | 274 | 21.2% | 56.6% | 22.3% |
| Long (5) | 205 | 30.2% | 43.4% | 26.3% |

*Share of nights by raw HRV. Low and high are the bottom and top quarter of all my nights.*

Long cycles had more low-HRV nights but also slightly more high ones, so HRV was more variable and not simply lower. Cycle by cycle, cycle length was not linked to the share of low-HRV nights (ρ = +0.25, p = 0.38). Using Garmin's own adaptive baseline there was no difference (about 5% low nights in both). HRV in the period and follicular phase had no link with cycle length (ρ = −0.09). I tested sleep, sleep stages, bedtime, HRV, resting HR, stress, respiration, Body Battery, steps, running, exercise and period length. None of them reliably separated my 5 long cycles from my 9 normal ones in the study window.

**Hypothesis.** My long cycles are most likely cycles where ovulation came late. HRV rises on the usual schedule, then stalls, and the luteal drop only arrives about two weeks before the late period. One possible cause is that energy, training or exam stress slows the ovulation signal. I can't test that with this data.

## 6. Stress and sleep stages

This section is the least eventful. Skip to section 7 if you prefer.

![Figure 12](portfolio/images/figure-12.png)

*Figure 12. Spearman correlations between Garmin stress and sleep stages. "Daytime stress" is the mean awake-time stress on the day before the night. "Sleep stress" is the mean stress during that night, which is largely the inverse of HRV, so expect strong links.*

Unsurprisingly, more stress goes with a worse sleep score and less total sleep. Deep sleep as a share of the night rises with stress. My hypothesis is that I get about the same amount of deep sleep each night, early on, and on stressed nights the later light sleep and REM get cut short. That would raise the deep share without changing deep hours.

![Figure 13](portfolio/images/figure-13.png)

*Figure 13. Sleep architecture by quintile of the previous day's mean daytime stress (each quintile is about 100 nights).*

Less stress goes with somewhat more sleep.

## 7. Marathon training block

![Figure 14](portfolio/images/figure-14.png)

*Figure 14. Weekly mean of per-run average heart rate (top) and weekly distance (bottom) from 25 Aug 2025 to race week. The race itself is excluded.*

![Figure 15](portfolio/images/figure-15.png)

*Figure 15. Each dot is one training week. The pace axis is reversed so faster is up. The dashed line is the least-squares fit.*

During training I found running easier when my HRV was higher, and the weekly data agree. Average run HR was slightly higher in high-HRV weeks, but not significantly (ρ = 0.07, p = 0.69). That fits how I trained, by effort and not by pace, so effort stayed roughly constant. It also means faster weeks were not simply harder-effort weeks.

![Figure 16](portfolio/images/weekly-pace-hrv.png)

*Figure 16. Weekly mean pace and weekly mean HRV, each in SDs from its training-period mean. Pace covers all runs except that week's long run (the longest run of the week, if at least 10 km), so higher means faster. The dotted line is race day.*

Once normalised, my pace follows HRV closely.

![Figure 17](portfolio/images/weekly-hr-pace-hrv.png)

*Figure 17. Each dot is one training week, with weekly mean run HR against weekly mean pace (both in SDs, excluding long runs). Colour shows that week's HRV. The dashed line is the least-squares fit.*

Figure 17 adds HR. As expected, HR rises with pace, but some weeks stand out. When HRV was high, pace was high and HR low (just before April, in February, and straight after November). When HRV was low, HR looked disproportionately high for a slower pace (just before January and April, mid-March and the end of December). With both in one model, higher-HRV weeks were faster at the same heart rate (β = −0.37, p = 0.001). HRV and HR together explain 38% of week-to-week pace, though part of this is the shared downward trend during the block.

### Was it the sleep or the HRV?

I often felt that bad sleep made my runs worse. HRV and sleep quality are closely linked (ρ = 0.51 weekly), so I tested them head to head. I then tested whether HRV's link with running goes through sleep (low HRV → worse sleep → worse run) or acts directly.

| Outcome | Through sleep (95% CI) | Direct HRV link (95% CI) |
|:--|:--|:--|
| Run efficiency, 7-day HRV (200 runs) | +0.03 [−0.05, +0.12] | +0.18 [+0.03, +0.33] |
| Run efficiency, prior night (197 runs) | ≈ 0 [−0.14, +0.01] | +0.13 [−0.00, +0.27] |
| Weekly pace (51 weeks) | ≈ 0 [−0.09, +0.18] | −0.35 [−0.62, −0.09] |

*Standardised coefficients, with sleep score as the mediator. Controls are a time trend, plus run distance and a long-run flag for run-level models. CIs come from 3,000 bootstrap resamples. Sleep hours as the mediator gave the same result.*

Low HRV did come with worse sleep, but once HRV was accounted for, sleep had no link with performance. Runs after my worst 10% of nights were no less efficient than the rest (p = 0.82). Only the 6 runs after less than 5 h of sleep hinted at a cost (−1.2%), which is too few to say. Within my normal range a bad night doesn't hurt a run. What matters is the fatigue that HRV picks up, especially as a 7-day trend.

### Resting heart rate through the block

![Figure 18](portfolio/images/figure-18.png)

*Figure 18. Weekly running HR, resting HR and HRV from the start of training. Grey bands are training phases.*

Through the block, running HR falls while resting HR rises and HRV falls. That pattern is consistent with accumulated fatigue, and it peaks in the same window as my longest cycle. Jul to Sep 2026 shows similar resting values without a training block, so training is not the only explanation.

| Period | Daytime RHR | Overnight RHR | HRV | Sleep score | Nights |
|:--|--:|--:|--:|--:|--:|
| Pre-training (Jun–Aug 2025) | 59.0 | — | 62.2 | 76.1 | 84 |
| Base build | 58.1 | 63.3 | 64.2 | 81.2 | 202 |
| 10-week block | 60.3 | 66.1 | 55.8 | 77.5 | 71 |
| 8 weeks post-race | 59.8 | 64.2 | 58.2 | 79.0 | 56 |
| Later (Jul–Sep 2026) | 60.8 | 65.6 | 55.0 | 81.2 | 66 |

## 8. Predicting sleep

| Factor (before the night) | Sleep score | Sleep length |
|:--|--:|--:|
| Later bedtime | −0.39 | −0.55 |
| Daytime stress (previous day) | −0.40 | −0.25 |
| Higher lowest Body Battery that day | +0.22 | +0.06 |
| Luteal phase | −0.19 | −0.06 |
| Resting HR (previous day) | −0.12 | −0.01 |
| Exercise, run km, steps, weekend | ≈ 0 | ≈ 0 |

*Spearman correlations between that night's sleep and information available before the night (489 nights).*

The two things I can control that matter most are going to bed earlier and having a less stressful day. Exercise, steps and weekends make almost no difference.

![Figure 19](portfolio/images/figure-19.png)

*Figure 19. Standardised regression coefficients predicting tonight's sleep score (left) and overnight HRV (right) from information available beforehand. Units are SDs of the outcome per SD of the predictor (phase and weekend are present vs absent). Newey–West (HAC, 7-day) errors account for day-to-day autocorrelation.*

Out-of-sample R² compares hold-out error with predicting the training mean. Values near 0 mean little predictive power beyond the average.

| Outcome | Nights | In-sample R² | Out-of-sample R² | Test MAE | Naive MAE |
|:--|--:|--:|--:|--:|--:|
| Sleep score | 476 | 0.32 | 0.42 | 6.4 | 8.3 |
| Overnight HRV | 476 | 0.40 | 0.44 | 7.8 | 10.7 |

## 9. Limitations

- This is a single subject (n = 1) and observational, so the results are correlations and not causal effects. Training, study stress, season and the cycle all changed over the same period.
- Several variables are built from each other, which weakens some results. Sleep score partly depends on stress, which Garmin derives from heart rate, so it is bound to track HRV.
- HRV is measured during the same sleep it is compared with, so the order "HRV → sleep" can't be fully separated.
- I rarely ran after very short nights (under 5 h), so severe sleep loss isn't tested.
- Only 14 completed cycles overlap with HRV data, so the direction test (Figure 9) has very low power.
- Ovulation is estimated, not measured. Irregular cycles (25–64 days here) make the 14-day luteal assumption less certain. Basal body temperature or LH tests would sharpen the phase boundaries.
- Garmin sleep staging from wrist PPG and accelerometry agrees only moderately with polysomnography, especially for deep vs light sleep. Garmin stress is itself derived from HRV, so stress and HRV links are partly built in.
- Weekly pace mixes easy runs, workouts and races. Efficiency (speed ÷ HR) partly adjusts for this, but terrain, heat and workout type are not controlled.

## 10. Further study

The next step is to test whether this pattern holds beyond one person. Using a larger dataset with wearable HRV and logged periods, I would split participants into regular cycles (24–35 days) and irregular cycles. I would then compare the HRV pattern across the cycle between the groups. I would check whether the drop before the period appears in both, whether its size differs, and whether irregular cycles show the long flat stretch before the late drop that my long cycles show.

A dataset with measured hormones would replace the estimated ovulation date with a measured one. A larger dataset that includes performance and training would show whether HRV tracks performance better than sleep in other runners too. Finding ways to reduce the drop in sleep and training quality would also be worth investigating.

## 11. Conclusion

My data suggest the menstrual cycle drives the biggest swings in my HRV. HRV is highest before ovulation and falls in the last five days before each period, whatever the cycle length. HRV is closely tied to how well I sleep and how I run, while how much I exercise barely changes my sleep. During marathon training my running HR fell while resting HR rose and HRV fell, which is consistent with accumulated fatigue. Poor runs tracked low HRV and not poor sleep, because once HRV was accounted for, sleep made no difference. My long cycles look like late ovulation and not a different HRV pattern, and nothing my Garmin measures reliably predicts them. All of this comes from one person and is correlational, so the next step is to test it on a larger dataset with measured hormones.

---

## Pipeline

```
Garmin GDPR export (JSON + raw FIT)  ─┐
Clover period-tracker export          ├─> etl.py (PySpark) ─> daily / runs / cycles tables ─> report.py ─> HTML + Markdown report
extract_fit_hrv.py (FIT → HRV csv)   ─┘
```

| File | What it does |
|---|---|
| `extract_fit_hrv.py` | Pulls nightly HRV (`hrv_status_summary` messages) from the watch's raw FIT files. These cover May to Sep 2025, which Garmin's Health Status JSON is missing. |
| `etl.py` | PySpark job that parses and flattens the Garmin JSON (sleep, health status, daily summaries, activities), decodes the Clover export, assigns cycle phases, and joins everything into one row per day and one row per run. |
| `report.py` | Statistics (Spearman with Fisher-z CIs, Kruskal–Wallis, Mann–Whitney, OLS with Newey–West errors and a time-ordered hold-out) and the Plotly dashboard. `--public` builds the portfolio version with personal dates removed, plus a Markdown file with static PNG figures. |
| `make_figures.py` | Builds the normal vs long cycle figure and the weekly pace, HR and HRV figures, and prints the weekly regression (β, R²) quoted in section 7. |
| `scan_fit.py` | Utility that inventories FIT file types and HRV-related messages. |

## Running it

Requires Python 3.11+ and Java 17 or 21 (for Spark).

```bash
python -m venv .venv && .venv/bin/pip install -r requirements.txt
export JAVA_HOME=$(/usr/libexec/java_home -v 21)   # macOS

# 1. HRV from raw FIT files (unzip DI_CONNECT/DI-Connect-Uploaded-Files/*.zip first)
.venv/bin/python extract_fit_hrv.py <unzipped fit dir> data/fit_hrv_raw.csv
# 2. Spark ETL
.venv/bin/python etl.py <export>/DI_CONNECT <clover export file> data data/fit_hrv_raw.csv
# 3. Reports
.venv/bin/python report.py data report.html                                   # full, private
.venv/bin/python report.py --public data portfolio/sleep-study.html           # portfolio-safe + .md
```

Training dates (base build start, race day) are set at the top of `etl.py` and `report.py`.

## Data

The raw exports and derived tables are not in this repository because they are personal health data. `data/` is git-ignored apart from the public findings text.
