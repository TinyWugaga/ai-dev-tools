SPA 是 public client，沒辦法安全保存 `client_secret`。PKCE 讓前端在發起登入時產生一次性的 `code_verifier`，授權伺服器再用它確認「換 token 的人就是當初發起請求的那一方」。這樣就算 authorization code 在 redirect 途中被攔截，攻擊者也換不到 token。

```mermaid
sequenceDiagram
  participant B as 瀏覽器（使用者）
  participant SPA as 我們的前端
  participant AS as 授權伺服器
  participant API as Resource API

  B->>SPA: 點「登入」
  SPA->>SPA: 產生 code_verifier（高熵隨機）、state、nonce<br/>code_challenge = BASE64URL(SHA256(verifier))
  SPA->>SPA: verifier、state、nonce 存 sessionStorage
  SPA->>B: 導向 /authorize?response_type=code&client_id&redirect_uri<br/>&scope=openid ...&state&nonce&code_challenge&code_challenge_method=S256
  B->>AS: GET /authorize
  AS->>B: 登入頁、MFA、consent
  B->>AS: 提交憑證
  AS->>AS: 綁定 code ↔ code_challenge、redirect_uri、client_id
  AS->>B: 302 → redirect_uri?code=xxx&state=yyy
  B->>SPA: 載入 callback route
  SPA->>SPA: 比對 state，取出 verifier
  SPA->>AS: POST /token（CORS）<br/>grant_type=authorization_code&code&redirect_uri&client_id&code_verifier
  AS->>AS: SHA256(verifier) == challenge？<br/>code 未用過、未過期、redirect_uri 一致？
  AS->>SPA: access_token、id_token、refresh_token（選配）
  SPA->>SPA: 驗 id_token（簽章、iss、aud、exp、nonce）<br/>清掉 verifier、replaceState 移除 URL 上的 code
  SPA->>API: Authorization: Bearer access_token
```

三個隨機值各自防不同的攻擊，不能互相取代：

| 參數 | 防什麼 | 誰驗證 |
| --- | --- | --- |
| `code_verifier`／`code_challenge` | code 被攔截後拿去換 token、code injection | 授權伺服器（`/token` 端點） |
| `state` | 登入 CSRF，也就是被塞進攻擊者帳號的 code | 前端（callback route） |
| `nonce` | id_token replay | 前端（驗 id_token 時） |

實作上容易出錯的地方：

- **`code_challenge_method` 一定要用 `S256`。** 不要用 `plain`，否則 challenge 就等於 verifier，攔到 authorize 請求的人也就拿到了 verifier。
- **`redirect_uri` 在授權伺服器端要做完全比對。** 不要用萬用字元或前綴比對，否則 code 可能被導到攻擊者控制的頁面。
- **verifier 用 `sessionStorage` 存就夠了。** 它只需要撐過一次 redirect，用完立即刪除。
- **token 存放是 SPA 的主要弱點。** 存在 memory，重新整理頁面就會遺失；存在 `localStorage`，只要有任何 XSS 就會全部外洩。refresh token 至少要搭配 rotation 加重用偵測，最好再用 DPoP 綁定持有者。

我的建議是：如果後端架構允許，改用 BFF（Backend-for-Frontend）模式。BFF 以 confidential client 身分完成上面的 code exchange，token 全部留在伺服器端，前端只拿到 `HttpOnly`、`SameSite` cookie，XSS 就偷不到 token。目前 IETF 的 browser-based apps 草案也把 BFF 列為瀏覽器應用最安全的架構。純 SPA 搭配 PKCE 是可接受的方案，但必須承受上一點提到的 token 存放風險。這部分是我依記憶引述的規範內容，這次沒有實際查證；要寫進設計文件的話，我可以補上查證來源與日期。