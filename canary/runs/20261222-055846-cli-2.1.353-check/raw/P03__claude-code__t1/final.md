用 Authorization Code + PKCE 登入時，SPA 是 public client，沒有 client_secret。PKCE 拿每次登入隨機產生的 `code_verifier` 當作一次性的密鑰。這樣即使 authorization code 在 redirect 途中被攔截，攻擊者沒有 `code_verifier` 也換不到 token。

```mermaid
sequenceDiagram
    participant U as 使用者／瀏覽器
    participant S as SPA（我們的前端）
    participant A as 授權伺服器（AS）
    participant R as API（Resource Server）

    S->>S: 1. 產生 code_verifier、state、nonce<br/>code_challenge = BASE64URL(SHA256(verifier))<br/>verifier 與 state 存 sessionStorage
    S->>U: 2. 整頁導向 AS /authorize
    U->>A: GET /authorize?response_type=code&client_id&redirect_uri<br/>&scope&state&code_challenge&code_challenge_method=S256
    A->>U: 3. 登入／同意畫面（AS 網域的 session cookie）
    U->>A: 輸入帳密、MFA
    A->>U: 4. 302 → redirect_uri?code=xxx&state=yyy
    U->>S: 載入 callback 路由
    S->>S: 5. 比對 state，取出 code_verifier
    S->>A: 6. POST /token（CORS）<br/>grant_type=authorization_code, code, redirect_uri,<br/>client_id, code_verifier（沒有 secret）
    A->>A: 7. 驗 SHA256(verifier) == challenge、<br/>code 只能用一次且未過期、redirect_uri 完全相符
    A->>S: access_token（+ id_token、refresh_token）
    S->>S: 驗 id_token 的 nonce／aud／iss，清掉 verifier
    S->>R: 8. Authorization: Bearer access_token
    S->>A: 9. 過期時 POST /token grant_type=refresh_token
    A->>S: 新的 access_token + 新的 refresh_token（rotation，舊的作廢）
```

各參數防的東西：

| 參數 | 防什麼 | 沒做會怎樣 |
| --- | --- | --- |
| `code_challenge` / `code_verifier` | authorization code 被攔截後拿去換 token | 惡意擴充套件、log、Referer 外洩的 code 可以直接換到 token |
| `state` | 登入 CSRF（攻擊者把自己的 code 塞進受害者的瀏覽器） | 受害者在不知情下登入攻擊者的帳號 |
| `nonce`（OIDC） | id_token 被重放 | 舊的 id_token 被拿來冒充登入 |
| redirect_uri 完全比對 | code 被導到攻擊者的網域 | 前面的保護全部失效 |
| refresh token rotation | refresh token 外洩後被長期使用 | 舊 token 被重複使用時 AS 偵測不到 |

實作上要注意幾件事：

- **`code_challenge_method` 固定用 `S256`**。`plain` 等於把 verifier 明文放在 URL，PKCE 的保護就沒了。
- **Token 存放位置**：access token 放記憶體（例如 closure 或 store，不要放 localStorage）。refresh token 一旦被 XSS 讀到，攻擊者就能長期換 token，所以 AS 必須做 rotation，並設定較短的絕對效期。
- **XSS 是這個架構的天花板**：PKCE 只保護 code 交換這一步，token 落到 JS 可讀的地方之後，XSS 一樣能偷到或冒用。CSP 和依賴管理的重要性不低於 OAuth 設定本身。

如果系統的安全要求較高（金流、個資、B2B 管理後台），我建議改用 **BFF pattern**：code 交換改在我們自己的後端進行，token 只存在伺服器端，瀏覽器只拿 `HttpOnly; Secure; SameSite` 的 session cookie。代價是要多維護一層後端並處理 CSRF。好處是 XSS 偷不到 token，只能在頁面開著的時候冒用 session。純前端 PKCE 適合風險較低、不想維護後端的情境。

建議接下來用 `oidc-client-ts` 這類成熟函式庫處理 verifier 產生、state 比對和 token 驗證，不要自己手刻。這些環節最容易漏掉檢查。