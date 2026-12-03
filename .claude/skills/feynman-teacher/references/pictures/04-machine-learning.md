# Feynman pictures · 04 Machine learning (Géron 1–9) and interpretation (Molnar)

**Géron 1–9**
- *Makine öğrenmesi* — Kural yazmak yerine örneklerden öğrenen çırak: yüzlerce "spam / spam değil" e-postayı görüp kendi kuralını çıkarır.
- *Train / test ayrımı* — Sınava hazırlanırken çözdüğün sorular (train) ile gerçek sınav soruları (test): sınav sorularını önceden görürsen notun yalan söyler (data leakage).
- *Overfitting / underfitting* — Overfit: soruları ezberleyen öğrenci, yeni soruda çuvallar. Underfit: hiç çalışmamış öğrenci, eski sorularda bile kötü.
- *Pipeline* — Fabrika bandı: eksikleri doldur → ölçekle → modele ver; aynı adımlar hem eğitimde hem tahminde aynı sırayla uygulanır.
- *Cross-validation* — Aynı öğrenciyi farklı deneme sınavlarıyla beş kez sınamak; tek bir sınavın şansına güvenmemek.
- *Precision / recall* — Balık ağı: precision, ağdaki şeylerin ne kadarı gerçekten balık; recall, denizdeki balıkların ne kadarını yakaladığın. Biri artınca öteki genelde düşer.
- *ROC / AUC* — Rastgele bir pozitif ile rastgele bir negatifi aldığında modelin pozitifi daha yükseğe koyma olasılığı. · Sınırı: dengesiz verilerde precision-recall eğrisi daha dürüst konuşur.
- *Gradient descent* — Sisli bir dağda en dik inişi hissederek adım adım vadiye inmek; adım boyu = learning rate (çok büyükse vadiyi atlarsın, çok küçükse hiç varamazsın).
- *Regularization* — Modele "fazla karmaşık olma" cezası: büyük ağırlıklara vergi koymak; Ridge herkesten biraz alır, Lasso bazılarını sıfırlar.
- *Karar ağacı* — "Evet / hayır" soruları oyunu: her soruda grubu en iyi ayıran soruyu seçer.
- *Ensemble / random forest / boosting* — Kalabalığın bilgeliği: çok sayıda farklı ağacın oylaması (forest); boosting'de her yeni öğrenci öncekinin hatalarına odaklanır.
- *Boyut indirgeme (PCA)* — Bir heykelin gölgesini en çok bilgi veren açıdan çekmek: 3B'den 2B'ye ama şekil hâlâ tanınır.
- *Kümeleme (k-means)* — Etiketsiz insanları, en yakın oldukları masa merkezine göre gruplamak ve merkezleri tekrar tekrar ortalamak.
- *Yapay sinir ağı (ANN)* — Katman katman küçük karar vericiler: her nöron girdileri tartıp toplar ve bir eşikten geçirir; katmanlar birlikte karmaşık kalıpları öğrenir.

**Molnar — interpretable ML**
- *Yorumlanabilir model* — Camdan saat: çarkları görürsün (lineer model, kısa ağaç). Kara kutu model: içini göremediğin saat.
- *Feature importance (permutation)* — Bir sütunu karıştırıp modelin ne kadar bozulduğuna bakmak: çok bozuluyorsa o sütun önemli.
- *PDP / ICE* — Diğer her şey sabitken tek bir düğmeyi (özelliği) çevirip tahminin nasıl değiştiğini izlemek; ICE bunu her kişi için ayrı çizer.
- *SHAP* — Takımın kazandığı ödülü, her oyuncunun katkısına göre adil paylaştırmak: her özelliğin bu tek tahmine katkısı. · Sınırı: katkı nedensellik değildir.
- *LIME* — Karmaşık bir modeli tek bir noktanın etrafında basit bir cetvelle yaklaşık anlatmak.
- *Counterfactual* — "Kredin reddedildi; gelirin 5.000 TL fazla olsaydı onaylanırdı" — sonucu değiştiren en küçük değişiklik.

