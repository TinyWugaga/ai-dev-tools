核心機制：前端先送出 `code_challenge`（雜湊），換 token 時才交出 `code_verifier`（原文）。授權伺服器比對兩者，因此只攔截到 authorization code 的人換不到 token。

```mermaid
sequenceDiagram
    participant B as 瀏覽器（導頁、網址列）
    participant S as SPA（我們的 JS）
    participant A as 授權伺服器
    participant R as API

    S->>S: 產生 code_verifier、state、nonce
    S->>S: code_challenge = BASE64URL(SHA256(code_verifier))
    S->>B: 暫存至 sessionStorage，導向 /authorize
    B->>A: GET /authorize（帶 code_challenge、state）
    A->>B: 登入與同意畫面
    B->>A: 使用者送出帳密／MFA
    A->>A: 將 code 綁定 code_challenge、client_id、redirect_uri
    A->>B: 302 redirect_uri?code=...&state=...
    B->>S: 載入 callback 頁，SPA 重新啟動
    S->>S: 比對 state，不符即中止
    S->>A: POST /token（fetch，帶 code、code_verifier）
    A->>A: 重算雜湊並比對 code_challenge
    A->>S: access_token（可能含 id_token、refresh_token）
    S->>S: 清除暫存值，用 replaceState 移除網址的 code
    S->>R: Authorization: Bearer access_token
```

## 兩個關鍵請求

```http
GET /authorize?response_type=code&client_id=spa&redirect_uri=https://app.example.com/callback
  &scope=openid%20profile&state=...&nonce=...&code_challenge=...&code_challenge_method=S256
```

```http
POST /token
Content-Type: application/x-www-form-urlencoded

grant_type=authorization_code&client_id=spa&code=...&redirect_uri=https://app.example.com/callback&code_verifier=...
```

`/authorize` 是整頁導向，不受 CORS 限制。`/token` 是跨來源 `fetch`，授權伺服器必須允許 SPA 的 origin。SPA 是 public client，所以 `/token` 不帶 `client_secret`。

## 各個值防什麼

| 值 | 誰驗證 | 防護對象 |
| --- | --- | --- |
| `code_verifier` | 授權伺服器 | code 被攔截後遭他人兌換 |
| `state` | SPA | 登入 CSRF；也可對應登入前的路由 |
| `nonce` | SPA，比對 `id_token` 內的值 | `id_token` 重放或注入 |
| `redirect_uri` | 授權伺服器，精確比對白名單 | code 被送到攻擊者的網址 |

`nonce` 和 `id_token` 屬於 OpenID Connect。OAuth 2.0 本身只處理授權，要確認「使用者是誰」就需要 OIDC（scope 加 `openid`），不要拿 access token 當身分證明。

## PKCE 不防 XSS

惡意腳本一旦在頁面內執行，就能讀取 JS 可存取的 token，或自行發起一次授權流程。token 的存放方式決定損害範圍：

- **BFF（推薦，適用於有後端或資料敏感）**：後端兌換並保管 token，瀏覽器只持有 `HttpOnly` session cookie。代價是多維護一層服務，還要處理 CSRF。XSS 仍可冒用當下的 session 發請求，但偷不走 token。
- **純 SPA**：access token 放記憶體並縮短效期，refresh token 啟用 rotation。代價是重新整理後要重新取得 token；靠隱藏 iframe 靜默登入，會受第三方 cookie 限制影響。
- **避免 `localStorage`**：token 會長期留存，XSS 可直接讀走。

實作上用 `oidc-client-ts` 或身分供應商的 SDK，不要手寫這套流程。常見的坑是 React StrictMode 在開發環境重複執行 effect，讓 callback 兌換兩次；code 只能用一次，第二次會得到 `invalid_grant`。