SPA 是 OAuth 的 **public client**，因為瀏覽器裡的程式碼無法保守保存 `client_secret`。使用 Authorization Code + PKCE 時，前端先建立一次性的 `code_verifier`，把它的雜湊送給授權伺服器；收到授權碼後，再用原始 `code_verifier` 換取 token。這樣即使授權碼被截取，沒有 verifier 也不能兌換。瀏覽器負責導向與回傳，前端負責建立 PKCE 資料、發出請求及處理回應，授權伺服器負責登入、授權與驗證。這是目前瀏覽器應用程式的建議流程。[RFC 10017](https://www.rfc-editor.org/rfc/rfc10017.html)；[RFC 7636](https://www.rfc-editor.org/rfc/rfc7636.html)

### 流程

```text
使用者          SPA 前端／瀏覽器                  授權伺服器
  │                    │                                │
  │ 點擊登入           │                                │
  ├───────────────────>│                                │
  │                    │ 建立 verifier、challenge、state│
  │                    │                                │
  │                    │ 導向 /authorize，帶 challenge  │
  │<───────────────────┼───────────────────────────────>│
  │                    │       使用者在授權伺服器登入   │
  │                    │       並同意授權               │
  │                    │                                │
  │                    │ redirect_uri?code=...&state=...│
  │                    │<───────────────────────────────┤
  │                    │ 驗證 state                     │
  │                    │                                │
  │                    │ POST /token，帶 code、verifier │
  │                    ├───────────────────────────────>│
  │                    │ 驗證 PKCE，回傳 token          │
  │                    │<───────────────────────────────┤
  │                    │ 使用 access token 呼叫 API     │
```

1. **前端開始登入。** SPA 為這次登入產生高熵隨機 `code_verifier`，並計算：

   ```text
   code_challenge = BASE64URL(SHA256(code_verifier))
   ```

   前端同時產生不可預測的 `state`，並暫存 verifier 與 state，以便回呼時比對。每次授權請求都應使用新的值；PKCE 建議使用 `S256`。[RFC 7636](https://www.rfc-editor.org/rfc/rfc7636.html)

2. **瀏覽器前往授權伺服器。** 前端導向授權伺服器的 `/authorize` endpoint，通常帶有 `response_type=code`、`client_id`、`redirect_uri`、`scope`、`state`、`code_challenge` 和 `code_challenge_method=S256`。這是瀏覽器導頁，使用者會在授權伺服器的網域登入並完成授權；SPA 不會收到使用者的密碼。

3. **授權伺服器回傳授權碼。** 授權成功後，授權伺服器將瀏覽器導回已登記的 `redirect_uri`，並附上短效、一次性的 `code` 和原本的 `state`。前端先比對 `state`；不符就中止流程。授權碼不是 access token，也不應當作登入憑證使用。

4. **前端用 verifier 兌換 token。** SPA 直接向授權伺服器的 `/token` endpoint 發出 HTTPS POST，提交 `grant_type=authorization_code`、`client_id`、`code`、完全相同的 `redirect_uri` 和原始 `code_verifier`。授權伺服器驗證授權碼與 PKCE：對 verifier 執行相同的 `S256` 計算，確認結果符合當初收到的 challenge；通過後回傳 token。因為 SPA 是 public client，不能靠內嵌 `client_secret` 保護自己。若 token endpoint 與 SPA 不同源，授權伺服器必須允許相應的 CORS 請求。

5. **前端建立登入狀態並呼叫 API。** SPA 可用 `access_token` 呼叫資源伺服器，通常放在 `Authorization: Bearer ...` header。資源伺服器驗證 token 的有效性與權限後回應。OAuth 本身處理的是授權；若要用它完成「登入」並取得使用者身分，通常會使用 **OpenID Connect（OIDC）**，加入 `openid` scope，並依 OIDC 規則驗證 `id_token`，包括 `nonce`、簽章、issuer、audience 與有效期限。

### 前端實作時的安全重點

- 回呼時先比對 `state`，並使用完全符合登記值的 `redirect_uri`。
- 使用 `S256`，不要把 `code_verifier` 放在授權導向 URL 中。
- 回呼處理完後，盡快從網址列移除 `code` 等參數，例如使用 `history.replaceState`。
- 不要把 `client_secret` 放進 SPA。PKCE 保護授權碼兌換，不會保護已被 XSS 讀取的 token；若採用純前端架構，token 儲存與 XSS 防護仍是風險考量。[RFC 10017](https://www.rfc-editor.org/rfc/rfc10017.html)；[RFC 9700](https://www.rfc-editor.org/rfc/rfc9700.html)

資料來源查閱日期：2026 年 12 月 4 日。