SPA 用 Authorization Code + PKCE 時，前端是 public client，沒有 client secret。PKCE 的作用是證明「拿 code 換 token 的人」就是「發起授權的人」：前端產生一組只有自己知道的 `code_verifier`，用它取代 client secret。

```mermaid
sequenceDiagram
    participant U as 使用者/瀏覽器
    participant FE as SPA 前端
    participant AS as 授權伺服器
    participant API as Resource API

    U->>FE: 點「登入」
    FE->>FE: 產生 code_verifier（隨機 43–128 字元）<br/>code_challenge = BASE64URL(SHA256(verifier))<br/>產生 state（防 CSRF）、nonce（OIDC）
    FE->>FE: verifier、state 存進 sessionStorage
    FE->>U: 302 / location 導向 /authorize
    U->>AS: GET /authorize?response_type=code&client_id&redirect_uri<br/>&scope&state&code_challenge&code_challenge_method=S256
    AS->>U: 登入頁 + 同意頁
    U->>AS: 輸入帳密 / MFA
    AS->>AS: 綁定 code ↔ code_challenge
    AS->>U: 302 redirect_uri?code=xxx&state=yyy
    U->>FE: 載入 callback 路由
    FE->>FE: 比對 state，取出 verifier，立刻清掉 URL 上的 code
    FE->>AS: POST /token（CORS）<br/>grant_type=authorization_code&code&redirect_uri<br/>&client_id&code_verifier
    AS->>AS: SHA256(verifier) == 存的 challenge？code 未用過、未過期？
    AS->>FE: access_token、id_token、refresh_token（rotation）
    FE->>FE: 驗 id_token 的 nonce/aud/iss/exp
    FE->>API: Authorization: Bearer access_token
```

**各步驟擋掉的攻擊**

| 機制 | 擋什麼 |
|---|---|
| `code_challenge` / `code_verifier` | code 被攔截（history、log、惡意 extension、custom scheme 劫持）後被拿去換 token |
| `state` | login CSRF，也就是攻擊者把自己的 code 塞進受害者的 callback |
| `nonce` | id_token 重放 |
| 嚴格比對 `redirect_uri` | code 被送到攻擊者控制的網址 |
| code 一次性、短效 | 重放 |
| refresh token rotation | refresh token 外洩後可以被長期使用 |

**實作上要注意的點**

- `code_challenge_method` 一律用 `S256`，不要用 `plain`。
- `/token` 由瀏覽器直接打，授權伺服器要對你的 origin 開 CORS。
- access token 放 memory，不要放 localStorage。
- refresh token 一定要搭配 rotation 和 reuse detection。

我的建議是：安全要求高的產品（金流、B2B、admin）改用 BFF（Backend-for-Frontend）。PKCE 只保護「code 換 token」這一段，token 換到之後還是在 JS 裡，只要有 XSS 就能讀走。BFF 的做法是讓後端當 confidential client 去換 token，瀏覽器只拿 `HttpOnly; Secure; SameSite` 的 session cookie，token 完全不進 JS。IETF 的「OAuth 2.0 for Browser-Based Apps」草案也把 BFF 列為最安全的架構。純 SPA + PKCE 適合後端不歸你管、或風險較低的場景。