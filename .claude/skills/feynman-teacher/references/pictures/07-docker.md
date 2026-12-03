# Feynman pictures · 07 Docker

- *Container* — Taşınabilir bir mutfak kutusu: içinde yemek, tarif, tencere ve baharat hepsi birlikte; hangi eve götürürsen götür aynı yemek çıkar. · Sınırı: sanal makine gibi ayrı bir bilgisayar değil, ana makinenin çekirdeğini paylaşır.
- *Image ve container farkı* — Image: dondurulmuş hazır yemek paketi (tarif + malzeme, değişmez); container: o paketten ısıtılıp masaya konmuş, çalışan tabak.
- *Dockerfile* — Paketin üretim tarifi: hangi tabanla başla, hangi malzemeyi ekle, en son hangi komutu çalıştır.
- *Katmanlar ve cache* — Pastanın katları: alttaki kat değişmezse tekrar pişirilmez; bu yüzden sık değişen şeyler (kodun) en üst katlara yazılır.
- *Volume* — Kutunun dışındaki buzdolabı: kutu atılsa da içindeki veri kalır.
- *Port mapping* — Binanın kapı numarası ile dairenin iç numarasını eşlemek: dışarıdan 8000'e gelen, içeride 80'e gitsin.
- *Docker Compose* — Birden fazla kutuyu (API, veritabanı, vektör DB) tek bir planla aynı anda kurup birbirine bağlamak.

