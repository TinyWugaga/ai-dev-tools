核心機制是：前端先送出 `code_challenge`（雜湊值），換 token 時才交出 `code_verifier`（原始值）。授權伺服器比對兩者，確認換 token 的與發起登入的是同一個 client，因此只攔截到 `code` 的人換不到 token。

```mermaid
sequenceDiagram
    autonumber
    participant B as 瀏覽器
    participant F as 前端 SPA
    participant A as 授權伺服器
    participant R as API

    B->>F: 點擊登入
    F->>F: 產生 code_verifier、state、nonce
    F->>B: 存入 sessionStorage，導向 /authorize
    B->>A: GET /authorize（帶 code_challenge、state）
    A->>B: 顯示登入與授權頁
    B->>A: 送出帳密／MFA／同意
    A->>B: 302 回 redirect_uri?code&state
    B->>F: 載入 callback route
    F->>F: 比對 state
    F->>A: POST /token（code + code_verifier）
    A->>A: 驗證 SHA256(verifier) == challenge
    A->>F: access_token（可含 id_token、refresh_token）
    F->>F: 清除暫存值與 URL 上的 code
    F->>R: Authorization: Bearer access_token
```

## 兩個關鍵請求

**1. 授權請求**：整頁導向，不是 `fetch`。

```
GET /authorize?response_type=code
  &client_id=...
  &redirect_uri=https://app.example.com/callback
  &scope=openid profile
  &state=...&nonce=...
  &code_challenge=BASE64URL(SHA256(code_verifier))
  &code_challenge_method=S256
```

**2. 換 token**：由前端 `fetch` 發出，授權伺服器必須對 SPA 的 origin 開放 CORS。

```
POST /token
Content-Type: application/x-www-form-urlencoded

grant_type=authorization_code&code=...&redirect_uri=...&client_id=...&code_verifier=...
```

請求裡沒有 `client_secret`，因為 SPA 是 public client，打包進 bundle 的 secret 等於公開。

## 各參數防什麼

| 參數 | 防護對象 | 由誰驗證 |
| --- | --- | --- |
| `code_verifier`／`code_challenge` | `code` 被攔截或注入後遭兌換 | 授權伺服器 |
| `state` | 登入 CSRF，也可對應登入前的路徑 | 前端 |
| `nonce` | `id_token` 重放（僅 OIDC） | 前端 |
| `redirect_uri` 完全比對 | `code` 被導到攻擊者網址 | 授權伺服器 |

OAuth 2.0 本身只處理授權。要確認「使用者是誰」，需要 OIDC：scope 加上 `openid`，並驗證 `id_token` 的 `iss`、`aud`、`exp`、`nonce`。

## Token 放哪裡

PKCE 只保護 `code` 的兌換過程，不防 XSS。惡意腳本一旦在頁面執行，就能讀取前端拿得到的 token，或自行發起一次新的授權流程。

- **純 SPA**：access token 放記憶體並設短效期；refresh token 要啟用 rotation。代價是重新整理後要重新取得 token，而依賴第三方 cookie 的 iframe silent renew 在部分瀏覽器會失效。
- **BFF**：由後端換取並保管 token，瀏覽器只持有 `HttpOnly` session cookie。代價是多維護一層後端，並要處理 CSRF。

我的建議是：有後端可用或涉及敏感資料時選 BFF；純靜態部署且風險較低時才選純 SPA。兩種做法都用成熟的函式庫（例如 `oidc-client-ts`），不要手寫流程。

## 常見的實作錯誤

- React StrictMode 在開發環境重複執行 effect，同一個 `code` 被兌換兩次，第二次回 `invalid_grant`。
- callback 頁載入第三方腳本，URL 上的 `code` 因此外洩。
- 把 access token 當成登入憑證解析；它是給 API 看的，前端應視為不透明字串。