# Business case (every SQL, Python/pandas, statistics and ML step)

Goal: analytical thinking — turning a vague business question into a metric, a query or model, a chart and a decision. You frame and interpret; I write the code and the chart. I don't have to write the interpretation (preference), but I see how it is built every time.

File: `business-case.md` in the lesson folder (English, goes to GitHub). Data: a public dataset (Olist, a Kaggle set, or the chapter's data) — never old local files.

## The flow

1. **Stakeholder question** (you write it, realistic and a little vague): *"Returns went up 20% last month. Why?"* Say who asks and what decision depends on it.
2. **Framing** (you show it, short):
   - Metric definition with numerator and denominator (*return rate = returned orders / delivered orders*), and its grain (per order? per item?).
   - 2–4 hypotheses (product, region, carrier, new customers) and which data would confirm or reject each.
   - Tables and joins needed; traps (double counting, time zones, partial month).
3. **I build it:** SQL or pandas, then one chart (Python: matplotlib/seaborn; choose the chart type with *Storytelling with Data* rules once those chapters are done). Hints follow `solving.md`.
4. **Interpretation** (you write, Turkish then English), each sentence tied to an output line:
   finding · size · caveat · so what · next check.
5. **Business summary** (you write, TR + EN), the report format:
   - Headline = the finding in one sentence with its number.
   - The chart, with a title that states the takeaway.
   - 3 bullets: evidence.
   - Recommendation and the next step (who does what).
6. **How to say it in an interview** (you write, English, 4–6 sentences, STAR-like): situation, metric, method, result, decision.
7. **Model output** (ML steps): what the model says, how good it is in business terms (cost of a false positive vs false negative), what not to trust, which features drive it (Molnar methods once taught), and the decision it supports.

## Interpreting charts and model outputs (teach every time a chart or model appears)

- Read the axes, units and scale before the shape. Say what is compared to what.
- Separate signal from noise: sample size, confidence interval or variance, seasonality.
- Correlation is not causation: name the confounder that could explain the pattern.
- For a model: baseline first, then the metric that matches the business cost, then calibration, then error analysis by segment.
