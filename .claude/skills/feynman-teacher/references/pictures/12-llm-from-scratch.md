# Feynman pictures · 12 LLM from scratch (Raschka)

- *LLM* — Milyonlarca kitabı okuyup "bu cümleden sonra hangi parça gelir?" oyununda çok iyi hale gelmiş bir öğrenci: cevabı parça parça (token) tahmin ederek yazar. · Sınırı: bilgisi eğitim gününde donmuştur ve bilmediğini kendinden emin bir şekilde uydurabilir (hallucination).
- *Tokenizer ve BPE* — Metni Lego parçalarına bölmek: sık geçen harf grupları tek parça olur, nadir kelimeler küçük parçalardan kurulur.
- *Token embedding* — Her Lego parçasına anlam haritasında bir konum vermek; eğitim boyunca konumlar düzelir.
- *Positional embedding* — Parçaların sırasını hatırlatan sıra numarası: "kedi köpeği kovaladı" ile "köpek kediyi kovaladı" farklıdır.
- *Self-attention (Q, K, V)* — Toplantıda her kelime bir soru sorar (query), herkes bir etiket taşır (key) ve bir bilgi paylaşır (value); soruya en uyan etiketlerin bilgisi daha çok dinlenir. `√d_k` bölmesi, puanların aşırı büyüyüp tek bir kişinin sesini bastırmasını önler.
- *Causal mask* — Sınavda kopya önlemi: her kelime sadece kendinden öncekilere bakabilir, gelecektekilere bakamaz.
- *Multi-head attention* — Aynı toplantıyı farklı gözlüklerle izleyen birkaç dinleyici: biri dilbilgisine, biri anlama, biri bağlama dikkat eder.
- *GPT bloğu* — Attention + küçük bir hesap katmanı + kısa yollar (residual) + normalizasyon; bu blok üst üste dizilir.
- *KV cache* — Uzun bir sohbette önceki sayfaların özetini tekrar okumamak için not tutmak: üretim hızlanır.
- *Pretraining* — Öğrencinin kütüphanedeki bütün kitapları "sonraki kelimeyi tahmin et" oyunuyla okuması. Loss: tahminin ne kadar şaşırdığının ölçüsü.
- *Temperature ve top-k* — Temperature: cevapta ne kadar risk alınacağı (düşük = hep en olası kelime, yüksek = daha yaratıcı); top-k: sadece en iyi k aday arasından seçmek.
- *Fine-tuning (sınıflandırma)* — Genel kültürlü öğrenciye tek bir işi öğretmek: e-postayı "spam / değil" diye ayırmak.
- *Instruction fine-tuning* — Öğrenciye "soru → güzel cevap" örnekleriyle talimat takip etmeyi öğretmek.
- *LoRA* — Koca kitabı yeniden yazmak yerine kenarına küçük yapışkan notlar eklemek: az parametre değişir, çok yer kazanılır.
- *DPO / preference tuning* — Aynı soruya iki cevaptan hangisinin daha iyi olduğunu göstererek öğrenciyi beğenilen cevaplara yönlendirmek.

