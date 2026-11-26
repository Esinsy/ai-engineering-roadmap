# 6 Aylık Python, LLM ve Claude Code Öğrenme Planı

> Bu dosya claude.ai'deki plan dokümanının çalışma kopyası. Plan değişirse burayı da güncelle.
> Hangi haftada olduğun `progress.md` dosyasında yazıyor.

Plan 24 hafta sürüyor, haftada yaklaşık 10 saat. İlk üç ay temeli kuruyor: Python, Linux, veri bilimi ve ML. Son üç ayda LLM'leri *Build a Large Language Model (From Scratch)* kitabıyla içeriden öğreniyorsun ve plan bir portföy projesiyle bitiyor. Claude Code ilk haftadan son haftaya kadar her aşamada kullanılıyor ve her ay bir katman derinleşiyor.

- **Ay 1, Python ve Linux temeli:** Terminal, git ve temel Python.
- **Ay 2, Veri bilimi Python'u:** pandas, NumPy, matplotlib ve ilk EDA projesi.
- **Ay 3, ML ve LLM'e giriş:** scikit-learn, OOP, test yazma, LLM kavramları, prompt yazma ve ilk skill.
- **Ay 4, Kitap başlıyor:** PyTorch (Ek A), tokenization; Claude Code'da subagent ve hook.
- **Ay 5, Kitabın çekirdeği ve API:** Attention, GPT modeli, pretraining; Claude API ve MCP.
- **Ay 6, Fine-tuning, eval ve proje:** Ölçülmüş bir portföy projesi ve Claude Code ile otomasyon.

Öğrenirken Claude ve Claude Code öğretmen rolünde: çözüm yazmaz, ipucu verir, kodunu inceler.

Real Python Pro üyeliğin var. Her konuya önce o konunun quiz'iyle başla; rahat geçersen konuyu atla.

## Ay 1: Python ve Linux temeli (Hafta 1–4)

| Hafta | Python | Linux ve Git | Claude |
| --- | --- | --- | --- |
| H1 | Real Python, Python Basics yolu: "Revisit Python Fundamentals". KodeKloud: Python Basics (~1,5 sa), hızlı tekrar için. | — | Anthropic Academy: Claude 101. |
| H2 | Real Python: "Python Control Flow and Loops" ve "Python Data Structures". | KodeKloud: Learning Linux Basics Course & Labs'e başla. | Her alıştırmanı Claude'a incelet. |
| H3 | Real Python: "Functions and Scopes" ve "Modules and Packages". | Linux Basics'i bitir (toplam ~5 sa). | — |
| H4 | Real Python: "Perfect Your Python Development Setup" (Git ve GitHub dahil). | KodeKloud: GIT for Beginners. | Real Python: Getting Started With Claude Code (~34 dk). |

## Ay 2: Veri bilimi Python'u ve Claude Code temelleri (Hafta 5–8)

Kaynaklar Real Python'un "Data Science With Python Core Skills" yolundan.

| Hafta | Python | Linux | Claude Code |
| --- | --- | --- | --- |
| H5 | "Using Jupyter Notebooks", "Introduction to pandas", "Explore Your Dataset With pandas", CSV ve JSON okuma | — | Anthropic Academy: Claude Code 101 (~1 sa 20 dk). |
| H6 | "The pandas DataFrame", "Data Cleaning With pandas and NumPy", "pandas GroupBy", concat() ve merge() | — | KodeKloud Claude Code For Beginners: "Getting Started" ve "Working with Claude Code" modülleri. |
| H7 | NumPy tutorial'ı, "Array Programming With NumPy", "Python Plotting With Matplotlib", "Plot With pandas" | KodeKloud: Shell Scripts for Beginners (~2 sa). | Real Python: "How to Write a CLAUDE.md File for Claude Code". `CLAUDE.md` dosyanı geliştir. |
| H8 | "Python Statistics Fundamentals" ve korelasyon | — | KodeKloud: "Code Review" modülü. |

**Ay sonu mini projesi (H7–H8):** Kaggle'dan bir veri seti seç ve uçtan uca bir EDA yap: veri temizleme, gruplama, grafik ve kısa bir yorum. Kodu sen yaz, Claude Code incelesin. Git ile commit'le ve GitHub'a koy.

## Ay 3: ML Python'u ve LLM'e giriş (Hafta 9–12)

ML kaynakları Real Python'un "Machine Learning With Python" yolundan.

| Hafta | Python ve ML | LLM | Claude Code |
| --- | --- | --- | --- |
| H9 | Real Python: "Object-Oriented Programming (OOP)" yolu. "Starting With Linear Regression in Python" ve "Splitting Datasets With scikit-learn and train_test_split()". | — | Alıştırmaları Claude Code'da yap; kodunu incelesin. |
| H10 | "Using k-Nearest Neighbors (kNN) in Python" ve "K-Means Clustering in Python". "Testing and Continuous Integration" yolundan pytest kısmı. | — | Anthropic Academy: Introduction to Agent Skills. İlk kendi skill'ini yaz (örn. EDA rutinin için). |
| H11 | "Building a Neural Network & Making Predictions With Python AI" ve "Python Deep Learning: PyTorch vs Tensorflow" | Andrej Karpathy: "Intro to Large Language Models" videosu. | — |
| H12 | — | KodeKloud: Prompt Engineering 101 (~5 sa). Real Python: "Prompt Engineering: A Practical Example". | İşinden 3 prompt'u yeniden yaz, önceki ve sonraki sonuçları karşılaştır. |

## Ay 4: Kitap başlıyor, Claude Code derinleşiyor (Hafta 13–16)

Kitabı ayrı bir `llm-from-scratch` klasöründe, kendi `CLAUDE.md` dosyası ve öğretmen skill'iyle çalışacaksın.

| Hafta | Kitap | Kurs | Claude Code |
| --- | --- | --- | --- |
| H13 | Ek A: PyTorch'a giriş | Anthropic Academy: Claude Code in Action'a başla. | `llm-from-scratch` klasörünü kur (`CLAUDE.md`, skill, `progress.md`). |
| H14 | Ek A'yı bitir, Böl. 1 | KodeKloud Claude Code For Beginners: "Advanced Features" modülü. | Plan mode'u dene: Claude önce planını göstersin, sen onayla. |
| H15 | Böl. 2: tokenization, dataloader | KodeKloud: Loop Engineering (~45 dk; sub-agents, worktrees, plugins). | İlk subagent'ını yaz (örn. tensor şekillerini kontrol eden bir gözden geçirici). |
| H16 | Böl. 2'yi bitir | — | İlk hook'unu kur (örn. her kod değişikliğinden sonra testleri çalıştıran bir hook). Örnekler: `anthropics/claude-code-playground`. |

## Ay 5: Kitabın çekirdeği, Claude API ve MCP (Hafta 17–20)

| Hafta | Kitap | Kurs | Claude Code |
| --- | --- | --- | --- |
| H17 | Böl. 3: self-attention, causal mask | Real Python: Using the Claude API in Python (SDK, system prompt, Pydantic ile JSON çıktısı). | İlk API çağrını yap. |
| H18 | Böl. 3: multi-head attention | Anthropic Academy: Building with the Claude API. | Attention ağırlıklarını ısı haritası olarak çiz. |
| H19 | Böl. 4: GPT modeli | KodeKloud: MCP For Beginners (~2,5 sa). | Claude Code'a bir MCP sunucusu bağla. |
| H20 | Böl. 5: pretraining, GPT-2 ağırlıkları | — | `anthropics/knowledge-work-plugins` reposundan `data` plugin'ini kur; kendi skill, subagent ve hook'unu bir plugin olarak paketle. |

## Ay 6: Fine-tuning, eval ve portföy projesi (Hafta 21–24)

| Hafta | Kitap | Kurs | Claude Code |
| --- | --- | --- | --- |
| H21 | Böl. 6: sınıflandırma için fine-tuning | Anthropic Academy: Claude Code in Action'ı bitir. | Headless kullanım: `claude -p` ile bir işi script içinden otomatikleştir. |
| H22 | Böl. 7: instruction fine-tuning, LLM ile değerlendirme | KodeKloud: AI Agents Fundamentals (opsiyonel). | 20–30 örnekten oluşan bir eval seti kur. |
| H23 | — | — | Portföy projesi. |
| H24 | Tampon: geride kalan bölümü bitir | — | README'yi yaz, mülakat hikayesini hazırla. |

**Portföy projesi:** Claude API ile çalışan bir veri analizi asistanı yap (örn. bir metrik tablosundan haftalık rapor yazan bir araç). H22'deki eval setiyle ölç: hangi durumlarda doğru, hangi durumlarda yanlış ya da uydurma sonuç veriyor? Projeyi Claude Code ile, kendi skill, subagent ve hook'larını kullanarak geliştir.

## Claude Code derinlik merdiveni

| Ay | Katman | Ne öğreniyorsun | Ay sonu çıktısı |
| --- | --- | --- | --- |
| 1 | İlk adımlar | Kurulum, temel komutlar, dosya okutma ve kod açıklatma | Claude Code kurulu, ilk oturumlar |
| 2 | Proje hafızası ve izinler | `CLAUDE.md`, izin modları, git ile çalışma, kod incelemesi | EDA projesi ve kendi `CLAUDE.md` dosyan |
| 3 | Skill'ler | `SKILL.md` yapısı, `description` yazma, slash komutları | İlk kendi skill'in |
| 4 | Subagent ve hook | Plan mode, subagent ile iş bölme, hook ile otomatik kontroller | Bir subagent ve bir hook |
| 5 | MCP ve plugin | Dış araçlara bağlanma, skill/subagent/hook'u plugin olarak paketleme | Kendi plugin'in |
| 6 | Otomasyon | Headless kullanım (`claude -p`), Claude Code'u script ve iş akışlarına gömme | Claude Code ile geliştirilmiş portföy projesi |

## Haftalık ritim (~9,5 saat)

| Gün | Ne yapılır | Süre |
| --- | --- | --- |
| Pazartesi akşam | Ana konu (Ay 1–3: Python/ML, Ay 4–6: kitap) | 1,5 sa |
| Salı akşam | O haftanın Claude veya Linux kursu | 1,5 sa |
| Çarşamba akşam | Ana konu | 1,5 sa |
| Perşembe akşam | Claude Code: o ayın katmanı | 1,5 sa |
| Cumartesi | Ana konu ve haftanın deneyi ya da mini projesi | 3 sa |
| Pazar | Haftayı gözden geçir, `progress.md` dosyasını güncelle | 30 dk |
| Her gün | İşte bir görevi Claude'la yap | 15–20 dk |

Geride kalırsan önce opsiyonel kursları atla. H24 tampon haftası.

## Bağlantılar

- Anthropic Academy: https://anthropic.skilljar.com/
- KodeKloud AI yolu: https://kodekloud.com/learning-path/ai
- KodeKloud Claude Code For Beginners: https://kodekloud.com/courses/claude-code-for-beginners
- KodeKloud Python Basics: https://learn.kodekloud.com/courses/python-basics
- KodeKloud Linux Basics: https://learn.kodekloud.com/courses/learning-linux-basics-course-labs
- KodeKloud Shell Scripts: https://learn.kodekloud.com/courses/shell-scripts-for-beginners
- KodeKloud GIT for Beginners: https://kodekloud.com/p/git-for-beginners
- Real Python öğrenme yolları: https://realpython.com/learning-paths/
- Real Python Data Science Core Skills: https://realpython.com/learning-paths/data-science-python-core-skills/
- Real Python Machine Learning: https://realpython.com/learning-paths/machine-learning-python/
- Real Python Coding With AI: https://realpython.com/learning-paths/coding-with-ai
- Real Python Getting Started With Claude Code: https://realpython.com/courses/getting-started-claude-code/
- Real Python Using the Claude API: https://realpython.com/courses/using-claude-api-python/
- Kitabın kod reposu: https://github.com/rasbt/LLMs-from-scratch
