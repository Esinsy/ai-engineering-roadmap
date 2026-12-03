# Feynman pictures · 08 Data engineering (DDIA, Konieczny, dbt, Airflow, Spark, documents → vectors)

**DDIA**
- *Güvenilirlik, ölçeklenebilirlik, bakım kolaylığı* — Bir köprü: yük altında çökmemeli (güvenilirlik), trafik artınca genişletilebilmeli (ölçek), yıllarca onarılabilmeli (bakım).
- *Veri modelleri* — Aynı bilgiyi farklı kaplarda saklamak: tablo (ilişkisel), klasör içinde belge (document), birbirine iplerle bağlı kartlar (graph).
- *İndeks* — Kitabın arkasındaki dizin: aramayı hızlandırır, ama her yeni sayfada dizinin de güncellenmesi gerekir (yazma maliyeti).
- *Replication* — Aynı defterin birkaç kopyasını farklı şubelerde tutmak; kopyalar arasında gecikme (lag) olabilir.
- *Sharding (partitioning)* — Telefon rehberini A–H, I–P, R–Z diye üç kitaba bölmek; bir kitap çok kalınlaşırsa (hot spot) sorun çıkar.
- *Transaction* — Banka havalesi: ya para bir hesaptan çıkıp diğerine girer, ya da hiçbir şey olmaz; yarım kalmaz.
- *Batch ve stream* — Batch: günün sonunda bütün fişleri toplu saymak; stream: her fiş geldiği anda saymak.
- *Consensus* — Bir grup arkadaşın, mesajlar gecikse de tek bir restoranda anlaşması.

**Konieczny — design patterns**
- *Ingestion (full / incremental)* — Full: her gün bütün depoyu baştan saymak; incremental: sadece dünden beri gelen yeni kutuları saymak.
- *Idempotency* — Asansör düğmesi: üç kez bassan da asansör bir kez gelir. Pipeline aynı işi tekrar çalıştırırsa veri iki katına çıkmamalı.
- *Dead-letter* — Postanede adresi okunamayan mektupların ayrı kutuya konması: bütün dağıtım durmaz, sorunlu mektuplar sonra incelenir.
- *Data quality kontrolü* — Fabrika bandındaki kalite kontrol istasyonu: bozuk parça bir sonraki istasyona geçmez.
- *Observability* — Arabadaki gösterge paneli: hız, yakıt, motor sıcaklığı; pipeline'ın ne kadar veri işlediği, ne kadar geciktiği, nerede hata verdiği.

**dbt, Airflow, Spark, Databricks**
- *dbt* — SQL tariflerinden oluşan bir yemek kitabı: her model bir tarif, tarifler birbirinin üzerine kurulur ve her birine tadım testi yazılır.
- *Airflow DAG* — Mutfak şefinin iş planı: hangi iş önce, hangisi hangisini bekler, saat kaçta başlar; iş başarısız olursa tekrar dener.
- *Spark* — Tek aşçının yetişemediği dev siparişi yüz aşçıya bölüp sonuçları birleştirmek. · Sınırı: küçük veride yüz aşçıyı organize etmek tek aşçıdan yavaştır.
- *Lazy evaluation (Spark)* — Sipariş listesini toplayıp "pişir" denene kadar ocağı yakmamak; Spark planı en sonda tek seferde optimize eder.
- *Databricks / lakehouse* — Ucuz büyük depo (data lake) ile düzenli raflı market (warehouse) aynı binada.

**Documents → vectors**
- *Parsing (docling)* — Taranmış bir dosyadaki yazıları, tabloları ve başlıkları düzgün metne çevirmek.
- *Chunking* — Uzun bir kitabı, her biri tek bir konuyu anlatan kartlara bölmek: kart çok küçükse anlam kopar, çok büyükse arama bulanıklaşır.
- *Embedding* — Her karta, anlamına göre bir haritada konum vermek: benzer anlamlı kartlar haritada yan yana düşer.
- *Vektör veritabanı* — Bu haritada "bana en yakın kartlar hangileri?" sorusunu çok hızlı cevaplayan kütüphaneci.

