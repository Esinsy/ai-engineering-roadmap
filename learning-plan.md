# Öğrenme planı: Python → ML → LLM → Claude ve Claude Code

Hedef: invent.ai Data Scientist–PM rolü için Python'u sağlamlaştırmak, ML'i uygulamalı öğrenmek, LLM'leri içten anlamak ve Claude ile Claude Code'u derinlemesine kullanmak.

Plan haftalara değil konulara bölünmüş. Sıra bir öneri; takip `progress.md` dosyasında. Her kaynağın ders listesi kendi klasörünün `README.md` dosyasında, kaynaktaki güncel sırayla.

## Klasör ağacı

```
ai-learning/
├── 01-python/real-python/
│   ├── python-basics/          3 yol · 47 ders
│   ├── intermediate-python/    11 yol · 142 ders
│   ├── advanced-python/        7 yol · 58 ders (3'ü opsiyonel)
│   └── data-science/01-data-science-core-skills/   21 ders
├── 02-linux-and-git/kodekloud/
│   ├── 01-linux-basics/                    10 modül
│   ├── 02-shell-scripts-for-beginners/     6 modül
│   └── 03-git-for-beginners/               7 modül
├── 03-machine-learning/hands-on-ml/        Géron: ön koşullar + 19 bölüm + Ek A–F
├── 04-llm/
│   ├── 01-foundations/         Karpathy · KodeKloud Prompt Engineering 101 · RP Prompt Engineering
│   └── 02-llms-from-scratch/   Raschka: setup · Ek A · Bölüm 1–7 (+ bonus klasörleri) · Ek B–E
├── 05-claude/
│   ├── anthropic-academy/      Claude 101 · Claude Code 101 · Agent Skills · Subagents · Claude Code in Action · Claude API · MCP
│   ├── kodekloud/              Claude Code For Beginners · MCP For Beginners · Loop Engineering · AI Agents Fundamentals
│   ├── real-python/            CLAUDE.md tutorial · Claude API in Python
│   └── claude-code-lab/        CLAUDE.md · izinler · skill · subagent · hook · MCP · plugin · headless
├── 06-projects/                EDA projesi · eval'li portföy projesi
├── data/  notes/
└── progress.md · learning-plan.md · study-guide.md · CLAUDE.md
```

Her ders/bölüm klasöründe: `lesson.ipynb` (kaynağı takip ederken), `exercise.ipynb` (alıştırmalar + kendi verimle), `notes.md`. KodeKloud modüllerinde notebook yerine `practice.md` (terminal komutları) var. Bölüm klasörlerinin `README.md` dosyaları alt başlıkları listeler.

## Aşamalar

| Aşama | Ana şerit | Yan şerit (Claude/araçlar) | Çıktı |
|---|---|---|---|
| 1. Python temelleri | RP Python Basics + Intermediate Python | Claude 101, Linux Basics, Shell Scripts, Git | Python'u rahat yazmak, terminal ve git |
| 2. Veri bilimi Python'u | RP Data Science Core Skills | Claude Code 101, KodeKloud CC for Beginners (1–4), CLAUDE.md tutorial, lab 01–02 | EDA projesi GitHub'da |
| 3. Klasik ML | Géron Bölüm 1–9 (+ ön koşullar, Ek C) | Agent Skills, Subagents, lab 03–04 | Kendi skill'in ve subagent'ın |
| 4. Derin öğrenme | Géron Bölüm 10–13 (+ Ek A) | Karpathy, prompt engineering, KodeKloud CC (5–6), Loop Engineering, lab 05, Claude Code in Action | PyTorch'u rahat kullanmak |
| 5. LLM'i sıfırdan | Raschka: setup, Ek A, Bölüm 1–7, Ek D, E, B | RP Claude API, Academy Claude API, Academy MCP, KodeKloud MCP, lab 06 | Kendi GPT'n, Claude API ile ilk araç |
| 6. İleri DL + ajanlar | Géron Bölüm 14–19 (+ Ek B, D, E, F) | AI Agents Fundamentals, lab 07–08 | Eval'li portföy projesi |
| 7. Advanced Python | RP Advanced Python | — | İhtiyaç oldukça |

## Neden bu sıra

- **Python önce:** kitaplar ve Claude API kodu Python bilgisini varsayıyor. Intermediate'in sonundaki pytest ve OOP, ML ve LLM kodunu okumak için gerekli.
- **Advanced Python sona:** concurrency, metaprogramming ve GUI ML/LLM öğrenmenin ön koşulu değil. Real Python sırası Advanced'i Intermediate'in hemen arkasına koyar; istersen Aşama 2'den önce yap, `progress.md` dosyasında taşıman yeterli.
- **Géron 1–13, Raschka'dan önce:** Raschka kitabı PyTorch ve sinir ağlarını biliyor varsayar. Géron Bölüm 10 PyTorch'u öğretir; böylece Raschka Ek A tekrar olur.
- **Géron 14–17, Raschka'dan sonra:** transformer'ı önce sıfırdan yazmak (Raschka), sonra Hugging Face ile kullanmak (Géron 14–15) daha kalıcı öğretir.
- **Claude Code baştan:** her aşamada bir özellik öğrenip o aşamanın işinde kullanıyorsun. Böylece Claude Code'u ayrı bir ders olarak değil, çalışma aracın olarak öğreniyorsun.

## Kaynaklar

| Kaynak | Bağlantı |
|---|---|
| Real Python learning paths | https://realpython.com/learning-paths/ |
| KodeKloud | https://learn.kodekloud.com |
| Géron, Hands-On Machine Learning with Scikit-Learn and PyTorch | https://github.com/ageron/handson-mlp |
| Raschka, Build a Large Language Model (From Scratch) | https://github.com/rasbt/LLMs-from-scratch |
| Anthropic Academy | https://anthropic.skilljar.com |
| Claude Code dokümantasyonu | https://code.claude.com/docs |
