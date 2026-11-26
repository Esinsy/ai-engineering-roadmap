# Python çalışma ortamı

## Bir kerelik kurulum

1. **Klasör hazır:** `~/Desktop/DE_2026/python-learning`
2. **VS Code'da aç:** VS Code → File → Open Folder → `python-learning`.
3. **Claude Code eklentisini kur:** VS Code'da Extensions paneline "Claude Code" yaz ve Anthropic'in eklentisini kur. Takılırsan resmî kurulum adımları code.claude.com/docs adresinde.
4. **İlk iş olarak kurulumu Claude Code'a yaptır.** Claude Code'u açıp şunu yaz:

   > CLAUDE.md ve README.md dosyalarını oku. Sonra benimle birlikte Python ortamını kur: `.venv` adında bir sanal ortam oluştur, requirements.txt'deki paketleri yükle, git'i başlat. Her komutu çalıştırmadan önce ne işe yaradığını bana açıkla.

   Claude Code'un çalıştıracağı komutlar kabaca şunlar:

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install -r requirements.txt
   git init
   git add .
   git commit -m "Çalışma ortamı kuruldu"
   ```

   Her komut için izin isteyecek. Ne yaptığını anladıktan sonra onayla. Bu, Claude Code'la ilk gerçek çalışman.

5. **VS Code'da Python yorumlayıcısını seç:** Komut paletinden (Cmd+Shift+P) "Python: Select Interpreter" → `.venv` içindekini seç.

## Her ders için akış

1. Real Python dersini tarayıcıda aç. Varsa önce quiz'ini çöz; rahat geçersen konuyu atla.
2. Videoyu 1,5x hızda izle, kodu `exercises/weekXX/` altına kendin yaz.
3. Claude Code'a incelet: "Kodumu incele, hata varsa ipucu ver, çözümü yazma."
4. Örneği `data/` altındaki kendi verinle tekrar yap.
5. Oturum sonunda: "progress.md'yi güncelle ve commit mesajı öner." Commit'i sen at.

## Ekran düzeni

- Sol: tarayıcıda Real Python.
- Sağ: VS Code (kod + Claude Code paneli).
