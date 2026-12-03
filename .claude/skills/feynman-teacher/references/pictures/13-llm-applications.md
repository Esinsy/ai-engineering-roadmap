# Feynman pictures · 13 LLM applications (Anthropic courses, cookbooks, RAG, agents, MCP)

- *API çağrısı (Messages)* — Bir uzmana mektup göndermek: kim olduğunu söyleyen giriş notu (system prompt), konuşma geçmişi (messages) ve cevabın en fazla kaç sayfa olacağı (max_tokens).
- *Token ve maliyet* — Taksimetre: hem senin yazdığın (input) hem gelen cevap (output) token başına ücretlendirilir.
- *Context window* — Uzmanın masası: masaya sığan kadar belge aynı anda okunabilir; sığmayan düşer.
- *Prompt engineering* — İyi bir iş tanımı yazmak: net talimat, rol, örnekler, istenen çıktı formatı; belirsiz brief, belirsiz iş.
- *Few-shot* — Yeni stajyere işi anlatırken 2–3 tane çözülmüş örnek göstermek.
- *Structured output* — Uzmandan cevabı serbest yazı değil, önceden çizilmiş bir forma (JSON şeması) doldurmasını istemek; Pydantic formu kontrol eder.
- *Tool use* — Uzmanın, cevap verirken hesap makinesi ya da veritabanı gibi araçları senden istemesi: "şu aracı şu girdilerle çalıştır" der, sonucu sen geri verirsin.
- *Prompt chaining* — İşi istasyonlara bölmek: biri özetler, sonraki özetten rapor yazar.
- *RAG* — Kapalı kitap sınavı yerine açık kitap sınavı: soruya cevap vermeden önce kütüphaneden ilgili sayfaları bulup önüne koymak. · Sınırı: yanlış sayfa getirilirse cevap da yanlış olur — retrieval kalitesi ölçülmelidir.
- *Hybrid search ve reranking* — Hem kelime eşleşmesiyle hem anlam benzerliğiyle aday sayfaları toplamak, sonra daha titiz bir hakemin bunları yeniden sıralaması.
- *Agent* — Hedefi verilen ve araçları kullanarak kendi adımlarını planlayan bir asistan: düşün → araç kullan → sonuca bak → tekrar. · Sınırı: her döngü maliyet ve hata riski demek; basit işlere agent gerekmez.
- *LangGraph* — Asistanın iş akışını bir metro haritası gibi çizmek: duraklar (node), hatlar (edge) ve yolculuk boyunca taşınan çanta (state).
- *MCP* — Elektronik cihazlar için USB standardı: bir aracı bir kez MCP sunucusu olarak yazarsın, MCP konuşan her asistan onu kullanabilir.
- *Guardrails ve prompt injection* — Prompt injection: bir belgenin içine gizlenmiş "önceki talimatları unut" notu. Guardrail: kapıdaki kontrol; gelen içeriği talimat değil veri olarak görmek ve tehlikeli eylemleri onaya bağlamak.
- *Extended thinking* — Uzmana cevaplamadan önce müsvedde kâğıdında düşünme süresi vermek.

