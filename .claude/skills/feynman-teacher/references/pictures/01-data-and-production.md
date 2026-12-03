# Feynman pictures · 01 Python — McKinney, production Python, visualization

**McKinney / NumPy**
- *ndarray* — Aynı tip yumurtaların dizildiği viyol: hepsi aynı boyda, sıra sıra; tek tek değil, viyolu bütün olarak işlersin. · Sınırı: Python listesi gibi farklı tipleri karıştıramazsın.
- *Vektörleştirme (vectorization)* — Bütün tabağı tek hamlede fırına vermek; döngü ise kurabiyeleri tek tek pişirmek. · Sınırı: arka planda yine döngü var, ama C'de ve çok hızlı.
- *Broadcasting* — Sınıfın her öğrencisinin notuna aynı 5 puanı eklemek: küçük olan (5) büyük olanın (tablo) şekline kendiliğinden yayılır. · Sınırı: şekiller uyumsuzsa yayılamaz, hata verir.

**McKinney / pandas**
- *Series ve DataFrame* — Series: etiketli tek sütun (isim → not); DataFrame: aynı satır etiketlerini paylaşan sütunlardan oluşan tablo.
- *Index* — Kitaptaki sayfa numarası: satırları onunla bulursun ve iki tabloyu birleştirirken eşleştirme onunla yapılır. · Sınırı: tekrarlı index'ler sürpriz sonuçlar verir.
- *`loc` / `iloc`* — loc: kapı numarasıyla adres (etiket), iloc: "soldan üçüncü kapı" (sıra).
- *Eksik veri (NaN)* — Anketteki boş kutu; ortalama alırken pandas onu varsayılan olarak atlar. · Sınırı: atlamak her zaman doğru değil; neden boş olduğunu sormak gerekir.
- *`merge`* — İki listeyi müşteri numarasıyla eşleştirmek (SQL JOIN). `validate=` ile "her müşteri bir kez olmalı" kuralını kontrol edersin.
- *groupby (split-apply-combine)* — Çamaşırları renklere ayır (split), her sepeti say ya da tart (apply), sonuçları tek tabloya yaz (combine).
- *pivot / melt* — Pivot: uzun alışveriş listesini aylara göre sütunlu tabloya çevirmek; melt: tersi.
- *Zaman serisi ve resample* — Günlük satış fişlerini haftalık zarflara koymak (resample); `shift` ise dünkü değere bakmak.

**Production Python**
- *Type hint* — Kutunun üstüne "içinde sadece sayı var" yazmak: Python zorlamaz, ama araçlar ve okuyan kişi anlar.
- *Pydantic* — Kapıdaki güvenlik: gelen verinin formunu kontrol eder, yanlış tipte veriyi içeri almaz ya da dönüştürür.
- *FastAPI / API* — Restoranın sipariş penceresi: belirli bir menüden (endpoint) sipariş alır, standart bir tabakta (JSON) teslim eder.
- *pytest* — Teslimattan önce her yemeği tadan kalite kontrol; kod değişince bütün tadımlar otomatik tekrar edilir.
- *Retry ve rate limit* — Telefon meşgul çalınca biraz bekleyip tekrar aramak; ama dakikada en fazla birkaç kez, karşı tarafı bunaltmadan.

**Visualization and storytelling**
- *Grafik seçimi* — Doğru alet: zaman içindeki değişim için çizgi, kategorileri karşılaştırmak için çubuk; pasta grafiği çoğu zaman yanlış alet.
- *Clutter* — Masadaki dağınıklık: kenarlıklar, gereksiz ızgara çizgileri, 3D efektler göz yorar ve mesajı gizler.
- *Dikkat odağı* — Sahnede tek spot ışığı: önemli çizgiyi renkli, gerisini gri yaparsın.
- *Başlıkta mesaj* — Gazete manşeti: "Satışlar" değil, "Mart'ta iadeler %20 arttı, sebep tek tedarikçi".

