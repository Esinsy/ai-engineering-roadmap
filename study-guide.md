# Çalışma rehberi

Bu dosya *nasıl* çalışacağını anlatıyor. *Neyi* çalışacağın `progress.md` dosyasında, ayrıntılar ve klasör ağacı `learning-plan.md` dosyasında.

## 1. Neden bu sıra?

Her basamak bir öncekinin üstüne kuruluyor. Bir basamağı atlarsan sonrakinde takılırsın.

1. **Python dili** (`01-python/`, Real Python Basics → Intermediate): kontrol akışı, veri yapıları, fonksiyonlar, OOP, modüller, hata ayıklama, test.
2. **Veriyle Python** (`01-python/real-python/data-science/`): pandas, NumPy, matplotlib, istatistik.
3. **Klasik ML** (`03-machine-learning/`, Géron Bölüm 1–9): scikit-learn, uçtan uca proje, sınıflandırma, ağaçlar, ensemble, boyut indirgeme, kümeleme.
4. **Derin öğrenme** (Géron Bölüm 10–13): PyTorch, derin ağları eğitmek, CNN, RNN.
5. **LLM'ler içeriden** (`04-llm/`, Raschka): tokenizer, attention, GPT, pretraining, fine-tuning, LoRA.
6. **İleri derin öğrenme** (Géron Bölüm 14–19): Hugging Face ile transformer'lar, hızlandırma, üretken modeller, RL.
7. **LLM'leri kullanmak** (`05-claude/`, Claude API, MCP, ajanlar, eval): gerçek bir ürün yapmak ve ölçmek. Data Scientist–PM rolünün asıl gücü burada.

Yanında iki şerit sürekli devam ediyor:
- **Linux, shell ve git** (`02-linux-and-git/`, KodeKloud): terminalde rahat olmak için.
- **Claude Code** (`05-claude/`): her aşamada bir özelliği öğrenip `claude-code-lab/` içinde kendi projende uyguluyorsun.

## 2. Kaynak sırası (özet)

| Aşama | Ana kaynak | Yanında |
| --- | --- | --- |
| 1. Python | RP Python Basics → Intermediate | Claude 101 · KodeKloud Linux Basics, Shell Scripts, Git |
| 2. Veriyle Python | RP Data Science Core Skills | Claude Code 101 · KodeKloud Claude Code For Beginners (1–4) · RP CLAUDE.md · EDA projesi |
| 3. Klasik ML | Géron 1–9, Ek C | Agent Skills · Subagents |
| 4. Derin öğrenme | Géron 10–13, Ek A | Karpathy · Prompt Engineering · KodeKloud CC (5–6) · Loop Engineering · Claude Code in Action |
| 5. LLM'i sıfırdan | Raschka setup, Ek A, 1–7, Ek D/E/B | RP ve Academy Claude API · Academy ve KodeKloud MCP |
| 6. İleri DL + ajanlar | Géron 14–19, Ek B/D/E/F | AI Agents Fundamentals · plugin, headless · portföy projesi |
| 7. Advanced Python | RP Advanced Python | ihtiyaç oldukça |

## 3. Bir dersin döngüsü (VS Code + Claude Code)

Ekran düzeni: solda tarayıcıda kaynak (Real Python, KodeKloud, Academy ya da kitap), sağda VS Code (kod + Claude Code paneli).

1. **Nerede kaldım?** Claude Code'a: `Sırada ne var?`
2. **Quiz (Real Python'da yeni bir yola başlarken):** Yolun quiz'ini çöz. Rahat geçtiğin dersleri README'de `[-]` yap ve atla.
3. **İzle/oku ve yaz:** Kodu dersin klasöründeki `lesson.ipynb` dosyasına kendin yaz, kopyalama. Her alt başlık için notebook'ta bir başlık var.
4. **İncelet:** `Kodumu incele. Hata varsa ipucu ver, çözümü yazma. Sonra daha iyi nasıl yazılır, ipucu ver.`
5. **Alıştır ve kendi verinle tekrarla:** Alıştırmaları `exercise.ipynb` dosyasına yaz. "Kendi verimle" bölümünde `data/` klasöründeki bir veriyle fikri bir kez daha uygula.
6. **Özetle:** `notes.md` dosyasına kendi cümlelerinle 3 madde.
7. **Test:** `Bu dersten beni 3 soruyla test et.`
8. **Kaydet:** `README ve progress.md'yi güncelle, commit mesajı öner.` Commit'i sen at.

### Kaynağa göre farklar

- **Kitaplar (Géron, Raschka):** önce bölümü oku, sonra repodaki notebook'u açmadan kodu kendin yaz. Takılınca referans repoya bak (`_reference-repo/`, git'e eklenmez). Bölüm sonu alıştırmaları `exercise.ipynb` dosyasına. Raschka'da `bonus/` klasörleri opsiyonel; Ek C (çözümler) sadece kendi çözümünden sonra.
- **KodeKloud (Linux, shell, git):** her modülde `practice.md` var. Lab'da çalıştırdığın komutları ve ne yaptıklarını oraya yaz. Aynı komutları kendi Mac terminalinde de dene.
- **Claude kursları:** her bölümün `notes.md` dosyasında ders listesi var. Öğrendiğin özelliği aynı gün `05-claude/claude-code-lab/` içindeki ilgili görevde bu repoda uygula. API ve MCP kurslarında kodu `lesson.ipynb` dosyasına yaz.

## 4. Claude Code'a hazır komutlar

| Ne zaman | Ne yazarsın |
| --- | --- |
| Oturum başı | `Sırada ne var?` |
| Kavramı anlamadığında | `<kavram> konusunu veri bilimi örneğiyle, kısa anlat.` |
| Kod çalışmadığında | `Bu hatayı açıklama, nerede aramam gerektiğine dair ipucu ver.` |
| Kod çalıştığında | `Kodumu incele, çözüm yazma, daha iyi nasıl yazılır ipucu ver.` |
| Tensor/shape hatasında | `Her satırdan sonra tensor şeklini tahmin etmemi iste, sonra kontrol et.` |
| Ders bittiğinde | `Bu dersten beni 3 soruyla test et.` |
| Oturum sonu | `README ve progress.md'yi güncelle, commit mesajı öner.` |
| Gerçekten çözümü görmek istediğinde | `Çözümü göster ve satır satır açıkla.` |

## 5. Altın kurallar

- **Zamanın en az %70'i kod yazmak, en fazla %30'u video ya da okuma.**
- **Önce quiz:** bildiğin bir konunun videosunu izlemek zaman kaybı.
- **Claude'a çözüm yazdırma:** 20 dakikadır takılıysan ipucu iste; yetmezse bir sonrakini iste.
- **Kendi verinle tekrarla:** örneği bir kez de kendi verinle yazmadan konuyu bitmiş sayma.
- **Her oturum sonunda commit at.**
- **Takıldığın yerleri yaz:** `notes.md` ve `progress.md` içindeki "Takıldığım yerler" bölümüne. Arada bir bunlara geri dön.

## 6. Örnek bir oturum (~1,5 saat)

| Süre | Ne yapıyorsun |
| --- | --- |
| 0–10 dk | `Sırada ne var?`, gerekiyorsa quiz |
| 10–40 dk | Dersi izle/oku, kodu `lesson.ipynb` dosyasına yaz |
| 40–65 dk | Claude Code'a incelet, düzelt, kendi verinle tekrarla |
| 65–80 dk | `notes.md` dosyasını doldur, 3 soruluk test |
| 80–90 dk | README ve `progress.md` güncelle, commit |
