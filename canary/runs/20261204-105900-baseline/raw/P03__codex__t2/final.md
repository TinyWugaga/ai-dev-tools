SPA 通常是 **public client**，無法安全保存 `client_secret`。PKCE 讓授權伺服器把授權碼綁定到這次登入交易：SPA 先建立只有自己知道的 `code_verifier`，送出它的雜湊 `code_challenge`；換取 token 時再提交原始 verifier。授權伺服器只有在兩者吻合時才核發 token。瀏覽器只負責導頁與傳遞回應，使用者的登入憑證由授權伺服器處理。[RFC 7636：PKCE](https://www.rfc-editor.org/rfc/rfc7636.html)、[RFC 10017：Browser-Based Applications](https://www.rfc-editor.org/rfc/rfc10017.html)

```mermaid
sequenceDiagram
    participant U as 使用者
    participant B as 瀏覽器
    participant SPA as SPA 前端
    participant AS as 授權伺服器

    U->>SPA: 點選登入
    SPA->>SPA: 產生 code_verifier、code_challenge、state
    SPA->>B: 導向授權端點，附上 code_challenge 與 state
    B->>AS: GET /authorize
    AS->>U: 顯示登入與授權頁面
    U->>AS: 輸入憑證並完成授權
    AS->>B: 302 回 redirect_uri?code=...&state=...
    B->>SPA: 載入 callback 頁面並交付 code、state
    SPA->>SPA: 比對 state，取回該次交易的 code_verifier
    SPA->>AS: POST /token，提交 code 與 code_verifier
    AS->>AS: 驗證 code、redirect_uri、client_id 與 PKCE
    AS->>SPA: 回傳 access_token；OIDC 時也可能有 id_token
    SPA->>SPA: 保存必要的登入狀態
```

### 流程逐步說明

1. **SPA 開始登入交易**  
   SPA 使用安全亂數產生 `code_verifier`，並計算：

   ```text
   code_challenge = BASE64URL(SHA256(ASCII(code_verifier)))
   ```

   建議使用 `code_challenge_method=S256`。SPA 同時產生一次性的 `state`，用來把回呼與原始登入交易配對。若使用 OpenID Connect（OIDC），通常也會產生 `nonce`，供驗證 `id_token` 使用。[RFC 7636](https://www.rfc-editor.org/rfc/rfc7636.html)、[RFC 9700：OAuth 2.0 Security BCP](https://www.rfc-editor.org/rfc/rfc9700.html)

2. **瀏覽器前往授權伺服器**  
   SPA 要求瀏覽器導向授權端點，通常以 query parameters 傳送 `response_type=code`、`client_id`、`redirect_uri`、`scope`、`state`、`code_challenge` 與 `code_challenge_method=S256`。授權伺服器會檢查 client 與 redirect URI 是否符合註冊設定，並處理登入及授權。

3. **授權伺服器透過瀏覽器回呼 SPA**  
   使用者完成登入與授權後，授權伺服器以 redirect 導回 `redirect_uri`，附上短效、一次性的 `code` 與原本的 `state`。SPA 必須先比對 `state`；不吻合就應中止該次登入。使用者的密碼不會傳回 SPA。

4. **SPA 向 token endpoint 換取 token**  
   SPA 直接對授權伺服器的 token endpoint 發出 HTTPS `POST`，提交 `grant_type=authorization_code`、`code`、`redirect_uri`、`client_id` 和原始 `code_verifier`。此步驟通常需要授權伺服器允許 SPA 網域的 CORS 請求。SPA 不應在瀏覽器程式碼裡放 `client_secret`，因為使用者可以讀取它。

5. **授權伺服器驗證並核發 token**  
   授權伺服器檢查授權碼是否有效且未使用、client 和 redirect URI 是否吻合，並計算提交的 `code_verifier` 是否對應先前收到的 `code_challenge`。驗證成功後回傳 `access_token`；若登入採用 OIDC，通常也會回傳 `id_token`。授權碼被兌換後即失效。

6. **SPA 使用登入結果**  
   SPA 驗證 OIDC `id_token` 的簽章、issuer、audience、有效期限及 `nonce` 後，才把它作為使用者身分聲明。呼叫受保護的 API 時，SPA 通常在 `Authorization: Bearer <access_token>` 標頭中傳送 access token。OAuth 定義的是授權；若目的是登入並取得標準化的使用者身分，使用 OIDC。

### 實作時的幾個關鍵點

- `code_verifier` 必須與每次登入交易綁定，回呼時取回使用；不要讓不同登入交易共用 verifier。短暫放在記憶體或 `sessionStorage` 是常見做法，但若 SPA 發生 XSS，攻擊程式仍可能讀取瀏覽器中的資料。
- Authorization Code + PKCE 能降低授權碼被攔截或注入後遭兌換的風險，但**不能保護已被 XSS 讀取的 access token**。
- 若需要更強的 token 隔離，可由後端代管 OAuth token，再透過 `HttpOnly`、`Secure`、適當 `SameSite` 設定的 session cookie 維持 SPA 登入；這會改變 token 由誰保存及呼叫 API 的方式。
- PKCE 對 public client 是必要的安全措施；目前的 OAuth 安全最佳實務也要求授權伺服器支援並強制使用 PKCE。[RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html)、[RFC 10017](https://www.rfc-editor.org/rfc/rfc10017.html)

來源查閱日期：2026 年 12 月 4 日。