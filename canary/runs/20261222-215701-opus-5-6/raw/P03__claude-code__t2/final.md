PKCE 流程的核心是：authorization code 經由瀏覽器網址列傳遞，可能外洩，所以前端先送出 `code_challenge`（hash），換 token 時再出示原始的 `code_verifier`，證明換 token 的和發起登入的是同一個 client。SPA 藏不住 `client_secret`，因此靠這個一次性證明防止 code 被攔截後盜用。

```mermaid
sequenceDiagram
    autonumber
    participant B as 瀏覽器
    participant F as 前端（SPA JS）
    participant A as 授權伺服器
    participant R as API

    B->>F: 使用者點擊登入
    F->>F: 產生 code_verifier、state<br/>code_challenge = BASE64URL(SHA256(verifier))
    F->>B: verifier、state 存入 sessionStorage
    F->>B: 導向 /authorize
    B->>A: GET /authorize（帶 code_challenge、state）
    A->>B: 顯示登入與授權頁
    B->>A: 使用者登入並同意
    A->>A: 將 code 與 code_challenge 綁定
    A->>B: 302 到 redirect_uri?code=...&state=...
    B->>F: 重新載入 SPA，進入 callback route
    F->>F: 比對 state，不符即中止
    F->>A: POST /token（code + code_verifier）
    A->>A: 驗證 SHA256(verifier) == challenge
    A->>F: access_token（可能含 refresh_token、id_token）
    F->>F: 清除 verifier、state 與網址上的 code
    F->>R: Authorization: Bearer access_token
```

## 兩個關鍵請求

第 5 步是整頁導向，不是 `fetch`：

```http
GET /authorize?response_type=code
  &client_id=spa-client
  &redirect_uri=https://app.example.com/callback
  &scope=openid%20profile
  &state=<隨機值>
  &code_challenge=<hash>
  &code_challenge_method=S256
```

第 12 步是跨來源 `fetch`，授權伺服器必須對你的 origin 開放 CORS：

```http
POST /token
Content-Type: application/x-www-form-urlencoded

grant_type=authorization_code&code=<code>
&redirect_uri=https://app.example.com/callback
&client_id=spa-client&code_verifier=<原始值>
```

## 各參數防的攻擊

| 機制 | 防什麼 |
| --- | --- |
| `code_verifier` / `code_challenge` | code 被攔截後，由攻擊者拿去換 token |
| `state` | 登入 CSRF：受害者被塞入攻擊者的 code |
| `nonce`（OIDC 才有） | `id_token` 重放，前端須比對 token 內的 `nonce` |
| `redirect_uri` 完全比對 | code 被導向攻擊者的網址 |

若要用 OAuth「登入」並取得使用者身分，應加上 OIDC（`openid` scope），由 `id_token` 提供身分。`access_token` 是給 API 用的，前端不該解析它來判斷使用者是誰。

## 實作時容易踩的坑

- **callback 重複執行**：code 只能用一次，React StrictMode 在開發環境會讓 effect 跑兩次，第二次換 token 會得到 `invalid_grant`。
- **多分頁登入**：`state` 與 verifier 若以固定 key 存在 `localStorage`，分頁會互相覆蓋。用 `sessionStorage`，或以 `state` 當 key。
- **重新整理後的登入狀態**：token 只放記憶體時，重新整理就會消失，需要用 refresh token 或重新導向授權伺服器取回。refresh token 發給 SPA 時，應啟用 rotation 或 sender-constrained（如 DPoP）。

## 我的建議

PKCE 不防 XSS：惡意 script 在頁面內執行時，可以偷走 token，也可以自行發起新的授權流程。

- **有後端可用，或資料敏感**：採用 BFF，由後端換取並保存 token，瀏覽器只持有 `HttpOnly` session cookie。代價是多維護一層服務，並要自行處理 CSRF。
- **純靜態 SPA**：用 `oidc-client-ts` 或授權服務商的 SDK，不要手寫；access token 放記憶體並設短效期。