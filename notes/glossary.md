# Glossary (Türkçe · English)

New terms from each lesson, added by Claude at `/done`. Use it before interviews in English.

| Türkçe | English | How to say it | Example |
|---|---|---|---|
| bölme | division | "ten divided by fifteen" / "ten over fifteen" | `10 / 15` → 0.666… |
| tam sayı bölmesi | floor division | "seven floor-divided by two" | `7 // 2` → 3 |
| kalan (mod) | remainder / modulo | "seven modulo two" | `7 % 2` → 1 |
| üs alma | exponentiation | "two to the power of three" | `2 ** 3` → 8 |
| kâr | profit | "profit equals sale price minus purchase price, times shares" | `(711.25 - 235.14) * 75` |
| fark | difference | "the difference between b and a" | `b - a` |
| oran | ratio | "the ratio of b to a" | `b / a` |
| bağlam | context | "it's added to the context" | CLAUDE.md is read into the context at session start |
| kapsam | scope | "the local scope" | `CLAUDE.local.md` = local scope, only me |
| birleştirilmiş (ezilmeden) | concatenated (not overridden) | "the files are concatenated, not overridden" | user + project CLAUDE.md are both in context |
| ihtiyaç olunca yüklenen | loaded on demand | "it loads on demand" | `01-python/CLAUDE.md` loads when Claude touches a file there |
| içe aktarma | import | "an at-import" | `@docs/style.md` inside CLAUDE.md |
| otomatik hafıza | auto memory | "Claude's auto memory" | `MEMORY.md` index, first 200 lines loaded |
| zorlama | enforcement | "CLAUDE.md is not enforcement" | a deny rule or a hook enforces; CLAUDE.md steers |
| uyum | adherence | "longer files reduce adherence" | keep CLAUDE.md under 200 lines |
| izin modu | permission mode | "switch to plan mode" | Manual, Accept edits, Plan, Auto |
| plan modu | plan mode | "Claude plans before it edits" | `claude --permission-mode plan` |
| izin kuralı | permission rule | "a deny rule" | `"deny": ["Read(./.env)"]` |
| yasakla / sor / izin ver | deny / ask / allow | "deny, then ask, then allow" | first match wins |
| ayar dosyası | settings file | "the local settings file" | `.claude/settings.local.json` |
| sınıflandırıcı | classifier | "the auto-mode classifier blocks risky actions" | Auto mode |
