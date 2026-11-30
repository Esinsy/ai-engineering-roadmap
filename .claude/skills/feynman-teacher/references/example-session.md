# Example session: SQL window functions (topic 03 SQL, lesson 4.1)

Shows the shape every lesson follows. "C" = Claude Code, "Ben" = me.

1. **Start of session** — C reads `progress.md`, asks 3 recall questions (one about `GROUP BY`, one about `LEFT JOIN` NULLs, one shortcut). Ben answers.
2. **Location** — C: `📍 03 SQL › DuckDB ileri SQL › Ders 4.1 Window functions` + folder `03-sql/04-advanced-analytics/01-window-functions/`.
3. **Real world (TR + EN)** — C: "Bir veri bilimcisi bunu her müşterinin son siparişini bulmak, churn modeli için 'son 30 gündeki kaçıncı alışveriş' özelliği üretmek ve her bölgenin en çok satan 10 ürününü çıkarmak için kullanır." Then the same in English.
4. **Simple picture** — C: "Okulda her sınıfın yoklama listesi düşün. Sıra numarası her sınıfta 1'den yeniden başlar. `PARTITION BY` sınıfı seçer, `ORDER BY` sıranın neye göre verileceğini, `ROW_NUMBER()` da numarayı."
5. **Hands-on** — C: "[SQL file] `practice.sql` dosyasına önce sadece `SELECT customer_id, order_purchase_timestamp FROM orders LIMIT 5` yaz, çalıştır, ne gördüğünü söyle." Ben runs it, pastes output. C waits each step, then adds `ROW_NUMBER() OVER (...)` piece by piece.
6. **Check question** — C: "PARTITION BY'ı tek cümleyle söyler misin?" If there's a gap, C explains again with another analogy.
7. **Precise version** — `ROW_NUMBER` vs `RANK` vs `DENSE_RANK`; window vs `GROUP BY` (rows kept vs collapsed); common mistake: filtering a window column in `WHERE`.
8. **Interpreting (C writes, TR + EN)** — From Ben's result (share of one-order customers), C writes the five-part interpretation and under each part says how it came from the output; then two similar work cases (subscription win-back timing, first-to-second purchase conversion in retail).
9. **Debugging drill** — C gives a query that filters `rn = 1` in the same `SELECT`'s `WHERE`. Ben runs it; C asks: "Hata hangi kelimede? SQL hangi sırayla çalışır?" Ben finds and fixes it with a CTE. C adds the line to the error log in `notes.md`.
10. **Practice** — exercises in `practice.sql` (written by C in English, no solutions). Ben solves, `check`.
11. **Interview question (StrataScratch via MCP)** — C: "Şimdi StrataScratch'ten window fonksiyonu etiketli orta bir soru: *Activity Rank* (link). Dosya: `interview-practice/sql/2026-12-02-activity-rank.sql`. 25 dakikan var."
    - Ben restates the question in English; C confirms.
    - Ben asks: "How should ties be broken?" C: "Alphabetically by user."
    - Ben works a 4-row example with a tie, writes a 3-bullet plan as comments, codes, thinks aloud.
    - `check` → C runs it: order is wrong on ties → "Eşitlikte sıralama kuralını hangi kısım belirliyor?" (hint level 1). Ben fixes it.
    - Follow-up: "RANK kullansaydın sonuç nasıl değişirdi?"
    - **C writes the STAR** (TR + EN in chat, English at the top of the file): which technique, where, why, how it was tested, result; then "Similar cases". C adds the row to `interview-practice/README.md`.
12. **Business summary (C writes, TR + EN)** — C writes the 5-sentence summary of the one-order share for a marketing manager, explains the job of each sentence, and adds the manager's likely questions with model answers.
13. **Reading** — C opens and checks a link (e.g. DuckDB's window functions documentation), says why it fits now, walks Ben through it section by section, then writes the summary and five answers (TR + EN) and saves the English version to `reading-notes.md` after Ben says `tamam`.
14. **Close (`done`)** — 3-question oral quiz; C writes the lesson summary with "what to use where" (TR + EN, English into `notes.md`); ticks the lesson, updates `progress.md`, runs the pre-push check from `github.md`, suggests `git commit -m "Add SQL window functions lesson practice"`, and says: "Bir sonraki ders: 4.2 CTE'ler. Bu konu bitince 'kohort ve elde tutma analizi' projesi açılacak; ön koşulların tamam."
