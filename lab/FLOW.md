# Akış

```mermaid
flowchart TD
  U["Kullanıcı<br/>Yetki: onaylar / reddeder"]
  C["AI istemcisi<br/>Yetki: yalnızca send_money çağırır"]
  A[("Onay kaydı<br/>alıcı, tutar, tek kullanım")]
  S{"MCP sunucusu<br/>★ ONAY KONTROLÜ ★"}
  L["actions.log<br/>Sunucu yazar"]
  X["BLOCKED"]
  U -->|istek| C
  U -->|approve.py| A
  A -->|approval_id, kullanıcı iletir| C
  C -->|id, alıcı, tutar| S
  S <-->|kontrol et, kullanıldı yap| A
  S -->|eşleşiyor| L
  S -->|red, değişmiş, kullanılmış| X
```

## Sınır
AI istemcisinin terminal veya dosya erişimi olmamalı. Olursa onayı kendisi üretebilir. Bu laboratuvar bunu teknik olarak engellemez.

Testler fonksiyonu doğrudan çağırır, gerçek bir MCP istemcisiyle henüz denenmedi.
