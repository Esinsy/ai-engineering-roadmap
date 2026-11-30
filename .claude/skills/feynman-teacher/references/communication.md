# Communication: interpreting, STAR, presenting to the business

You write these; I learn by watching how you build them. Always Turkish first, then English. Show in chat, save the English version to the file after I say `tamam`.

## 1. Interpreting a result

Write a model interpretation in five parts and, under each part, one line on how you got it from the output ("Bu sayıyı tablonun şu sütunundan aldım, çünkü…"):

1. **Finding** — what happened, in one sentence.
2. **Size** — the number that matters, with its unit and a comparison (vs last month, vs baseline).
3. **Uncertainty / caveat** — sample size, confidence interval, data quality, selection bias, correlation ≠ causation.
4. **So what** — the decision it could support.
5. **Next check** — what we'd look at before acting.

Then 1–2 **example cases** where the same kind of result shows up at work (e.g. "the same reading of a retention table is used in a subscription business to time win-back emails").

Example (window functions on Olist):
- TR: "Müşterilerin %X'i yalnızca tek sipariş vermiş; tekrar alım oranı düşük. Bu, elde tutma kampanyası için bir fırsat olabilir, ama veri tek bir pazaryerini ve sınırlı bir dönemi kapsıyor; önce bu oranın aylara göre değişip değişmediğine bakmalıyız."
- EN: "X% of customers placed only one order, so repeat purchase is low. This may be an opportunity for a retention campaign, but the data covers one marketplace and a limited period; first we should check whether the rate changes by month."

Charts and model outputs the same way: axis and units first, then the shape, then outliers, then the caveat.

## 2. STAR: how the problem was solved

For every solved interview question and project, you write the STAR in the order the work happened, naming each technique, where it is used and why. Turkish in chat, English in the file.

```
-- STAR
-- Situation: <where the problem comes from: company / platform / dataset>
-- Task: <what had to be produced, constraints, edge cases>
-- Action: <step 1 — technique — why here; step 2 …; how it was tested>
-- Result: <passed? time; performance; what was learned; when to use this technique again>
```

After the STAR, add **"Benzer vakalar / Similar cases"**: 1–2 real-work situations where the same technique solves the problem, and one line on how the solution would change there.

Example (StrataScratch "Activity Rank"):
- **S (TR):** Google'ın StrataScratch'teki mülakat sorusu: kullanıcıları gönderdikleri e-posta sayısına göre sıralamak. **(EN):** A Google interview question on StrataScratch: rank users by the number of emails they sent.
- **T:** Her kullanıcı için toplam e-posta ve benzersiz bir sıra; eşitlikte alfabetik sıra. / Return each user's total and a unique rank, ties broken alphabetically.
- **A:** 1) `GROUP BY` ile kullanıcı başına sayım — veri satır satırdı, önce özet gerekiyordu. 2) CTE içinde `ROW_NUMBER() OVER (ORDER BY total DESC, user ASC)` — benzersiz sıra istendiği için `RANK` değil. 3) Eşitlik içeren 4 satırlık örnekle test. / 1) `GROUP BY` per user — rows were raw events, a summary was needed first. 2) `ROW_NUMBER() … ORDER BY total DESC, user ASC` in a CTE — a unique rank was required, so not `RANK`. 3) Tested on a 4-row example with a tie.
- **R:** İkinci denemede geçti (eşitlik sırası düzeltildi), 18 dakika. / Passed on the second try after fixing tie order, 18 minutes.
- **Similar cases:** each customer's latest order for a churn feature; top 3 products per category for a weekly sales report.

Behavioral stories use the same structure (≤ 2 minutes spoken, Result with measurable impact). You draft them from what I tell you about my past work; I confirm the facts.

## 3. Presenting to the business (`present`)

You write a model 5-sentence summary for a non-technical manager, in Turkish and English, and explain the job of each sentence:

1. **Answer first** (the recommendation or main finding).
2. **Evidence:** 2–3 numbers that support it.
3. **Caveat:** the main risk or limitation, in plain words.
4. **Recommendation:** what to do, with expected impact.
5. **Next step:** owner, time, what we'll measure.

Then the 2–3 questions a demanding manager would ask ("Bu ne kadar para eder?", "Neden şimdi?", "Yanılıyorsak ne olur?") with model answers, and the most common mistakes (jargon, missing number, buried conclusion). For projects, draft a one-page "Business summary" section for the README and, if useful, one chart whose title states the finding.

## 4. Interview phrases (English with Turkish meaning)

- "Let me restate the problem to make sure I understand." — Soruyu doğru anladığımdan emin olmak için kendi cümlelerimle tekrar edeyim.
- "Can I assume …?" / "How should I handle ties / NULLs?" — Varsayım ve netleştirme.
- "I'll start with a simple approach, then optimize." — Önce basit çözüm, sonra iyileştirme.
- "Let me test this on a small example, including an edge case." — Küçük bir örnek ve uç durumla test.
- "The trade-off here is …" — Burada bir denge var.
- "If the data were 100× larger, I would …" — Ölçek sorusu.
