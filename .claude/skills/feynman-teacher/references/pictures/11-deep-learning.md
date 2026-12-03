# Feynman pictures · 11 Deep learning (Géron 10–19)

- *PyTorch tensor ve autograd* — Tensor: çok boyutlu sayı tablosu. Autograd: her hesabı not alan bir muhasebeci; sonunda "bu sonucu her girdi ne kadar etkiledi?" sorusunu (gradient) kendisi hesaplar.
- *Eğitim döngüsü* — Tahmin et → hatayı ölç → hatanın kimden geldiğini geriye doğru dağıt (backprop) → ayarları biraz düzelt; bunu binlerce kez tekrarla.
- *Vanishing/exploding gradient, batch norm, dropout* — Uzun bir kulaktan kulağa oyununda mesajın kaybolması ya da abartılması; batch norm her katmanda sesi standart seviyeye getirir; dropout bazı oyuncuları rastgele dinlenmeye gönderip takımın tek kişiye bağımlı olmasını önler.
- *CNN* — Bir resmi küçük bir büyüteçle karış karış taramak: önce kenarları, sonra şekilleri, en sonda nesneleri tanır.
- *RNN* — Bir cümleyi kelime kelime okurken aklında bir özet tutmak. · Sınırı: çok uzun cümlede baştakini unutur.
- *Attention* — Bir cümleyi çevirirken, her kelime için kaynak cümlenin en ilgili kelimelerine bakmak; herkes herkese ne kadar dikkat edeceğini ağırlıklarla belirler.
- *Transformer* — Sırayla okumak yerine bütün kelimelerin aynı anda birbirine baktığı bir toplantı (self-attention); kelimelerin sırasını konum bilgisi (positional encoding) taşır.
- *Vision transformer* — Bir resmi pul gibi karelere bölüp her kareyi bir kelime gibi işlemek.
- *Quantization / mixed precision* — Sayıları daha az haneyle yazmak: biraz hassasiyet kaybedip çok yer ve hız kazanmak.
- *Autoencoder* — Bir resmi küçük bir özete sıkıştırıp tekrar açabilmek; özet, resmin en önemli bilgisi olur.
- *GAN* — Kalpazan ile polis yarışı: biri sahte üretir, diğeri yakalamaya çalışır, ikisi de gelişir.
- *Diffusion* — Bir resme adım adım gürültü ekleyip sonra bu süreci tersine çevirmeyi öğrenmek: saf gürültüden resim çıkarmak.
- *Reinforcement learning* — Köpeğe ödülle öğretmek: doğru hamle ödül getirir, ajan zamanla ödülü en çok getiren davranışı öğrenir.

