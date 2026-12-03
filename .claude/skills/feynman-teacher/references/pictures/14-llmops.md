# Feynman pictures · 14 AI engineering / LLMOps (Huyen, evals, observability)

- *Foundation model* — Genel kültürü çok geniş, her işe uyarlanabilen bir mezun; sen onu kendi işine göre yönlendirirsin.
- *Sampling* — Aynı soruya her seferinde biraz farklı cevap verebilen bir konuşmacı: olasılıklı üretim yüzünden tekrar edilebilirlik garanti değildir.
- *Eval (değerlendirme)* — Yeni bir aşçıyı işe almadan önceki tadım sınavı: hep aynı yemek listesi (altın veri seti), puanlama kuralları ve her değişiklikten sonra tekrar tadım (regresyon testi).
- *LLM-as-judge* — Yemekleri başka bir aşçının puanlaması. · Sınırı: hakemin de yanılabileceği için puanlarının insan puanlarıyla uyumu (agreement) ölçülmelidir.
- *Error analysis* — Kötü puan alan yemekleri tek tek açıp sebeplerine göre gruplamak: tuz mu, pişirme mi, malzeme mi?
- *Observability / tracing (Langfuse)* — Her siparişin mutfaktaki yolculuğunun kamerayla kaydı: hangi adım ne kadar sürdü, kaç token harcandı, nerede hata oldu.
- *Fine-tuning ne zaman* — Prompt'a ve RAG'a rağmen davranış ya da format tutmuyorsa öğrenciyi ek dersle eğitmek. · Sınırı: bilgi eklemek için çoğu zaman RAG daha ucuz ve güncel tutulabilir.
- *Dataset engineering* — İyi bir ders kitabı hazırlamak: temiz, çeşitli, doğru etiketli örnekler; az ama kaliteli çoğu zaman çok ama kirliden iyidir.
- *Inference optimization* — Mutfağı hızlandırmak: küçük model, önbellek (cache), toplu sipariş (batching), sayıları sıkıştırma (quantization).
- *Gateway ve routing* — Siparişi doğru aşçıya yönlendiren garson şefi: basit soru küçük ve ucuz modele, zor soru büyük modele.
- *Kullanıcı geri bildirimi* — Müşteri yorum kartları: ürünü iyileştirmek için en değerli veri.

