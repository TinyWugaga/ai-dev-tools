SPA 走 Authorization Code + PKCE 的核心是：前端自己產生一次性的 `code_verifier`，授權伺服器只看到它的雜湊 `code_challenge`；最後換 token 時再交出原值，所以就算 authorization code 在 redirect 途中被攔截也沒用。

```mermaid
sequenceDiagram
    participant U as 使用者/瀏覽器
    participant SPA as 前端 SPA
    participant AS as 授權伺服器
    participant API as Resource Server

    U->>SPA: 點「登入」
    SPA->>SPA: 產生 code_verifier（高熵亂數）<br/>code_challenge = BASE64URL(SHA256(verifier))<br/>產生 state（防 CSRF），nonce（OIDC 時）<br/>verifier + state 存 sessionStorage
    SPA->>U: window.location = /authorize?response_type=code<br/>&client_id&redirect_uri&scope<br/>&state&code_challenge&code_challenge_method=S256
    U->>AS: GET /authorize
    AS->>U: 登入頁 / 同意頁（使用者在 AS 網域輸入帳密）
    U->>AS: 送出帳密
    AS->>AS: 記住這次的 code_challenge 並綁到 code
    AS->>U: 302 → redirect_uri?code=xxx&state=yyy
    U->>SPA: 載入 callback 路由
    SPA->>SPA: 比對 state，不符就中止
    SPA->>AS: POST /token (CORS)<br/>grant_type=authorization_code&code<br/>&redirect_uri&client_id&code_verifier
    AS->>AS: SHA256(code_verifier) == 存的 code_challenge？<br/>code 一次性、短效、redirect_uri 須一致
    AS->>SPA: access_token（+ id_token、refresh_token）
    SPA->>SPA: 清掉 verifier、用 history.replaceState 移除 URL 上的 code
    SPA->>API: Authorization: Bearer access_token
```

三方的分工：

| 角色 | 負責 | 不碰的東西 |
|---|---|---|
| 瀏覽器 | 執行 redirect、承載 AS 的登入 session cookie | — |
| SPA | 產生 verifier、challenge、state，處理 callback，換 token，帶 token 呼叫 API | 使用者帳密 |
| 授權伺服器 | 驗證身分、綁定 challenge、驗證 verifier、簽發 token | — |

SPA 是 public client，沒有 `client_secret`。PKCE 就是用來取代 secret 的，綁定的單位是「這一次授權請求」，不是「這個 client」。

實作上容易出錯的地方：

- **`code_challenge_method` 一定要用 `S256`。**`plain` 等於把 verifier 明文送出，PKCE 就失去作用了。
- **`state` 和 PKCE 解決的問題不同，兩個都要做。**`state` 防的是登入 CSRF，PKCE 防的是 code 被攔截後拿去換 token。用 OIDC 時還要驗 `id_token` 裡的 `nonce`。
- **`redirect_uri` 要在 AS 上精確註冊。**不要用萬用字元，否則 code 可能被導到攻擊者的頁面。
- **access token 放 memory，不要放 localStorage。**放 localStorage 的話，一個 XSS 就能把 token 整個讀走。重新整理頁面後，用 refresh token 或 silent renew 補回 token。
- **refresh token 要開 rotation，並且設短效期。**現在主流瀏覽器擋第三方 cookie，用 iframe 做 silent renew 常常失效，所以 refresh token rotation 已經變成主要的續期方式。

我的建議是：如果後端可控，改用 BFF（Backend-for-Frontend）架構。由後端當 confidential client 完成整個 PKCE 流程，token 不進瀏覽器，前端只拿 `HttpOnly` + `SameSite` 的 session cookie。純 SPA + PKCE 在 XSS 面前的防線本質上比較弱，因為 token 就在 JS 拿得到的地方，PKCE 只保護到換 token 為止。IETF 的「OAuth 2.0 for Browser-Based Applications」草案也把 BFF 列為首選架構。這份草案的現況我這次沒有查證，要寫進設計文件的話，我再去確認最新版本。