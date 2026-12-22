SPA 是 OAuth 的 **public client**：程式碼會送到使用者的瀏覽器，無法保密 `client_secret`。因此瀏覽器端不能靠 client secret 證明身分；PKCE 改用每次登入專屬的隨機 verifier，讓授權碼只能由發起該次登入的 SPA 兌換。

```mermaid
sequenceDiagram
    actor U as 使用者
    participant B as 瀏覽器
    participant SPA as SPA 前端
    participant AS as 授權伺服器
    participant API as 資源伺服器（API）

    U->>SPA: 點擊登入
    SPA->>SPA: 產生 verifier、challenge、state
    SPA->>B: 導向 authorization endpoint
    B->>AS: authorization request（code、challenge、state）
    AS->>U: 登入並取得授權
    AS->>B: redirect_uri?code=...&state=...
    B->>SPA: 載入 callback
    SPA->>SPA: 比對 state，取出 code 與 verifier
    SPA->>AS: POST token endpoint（code、verifier）
    AS->>AS: 驗證 code、client、redirect_uri、PKCE
    AS-->>SPA: access token（及可能的 refresh token）
    SPA->>API: API request，Authorization: Bearer ...
    API-->>SPA: 受保護的資源
```

### 流程逐步說明

1. **SPA 開始登入並建立一次性資料。**  
   SPA 用瀏覽器的安全隨機數產生 `code_verifier`，再計算：

   ```text
   code_challenge = BASE64URL(SHA256(ASCII(code_verifier)))
   ```

   同時產生隨機的 `state`，並暫存在這次登入可取回的位置。Verifier 必須留在 SPA 端；它不會放進授權請求。`S256` 是建議使用的 PKCE 方法。〔RFC 7636〕(https://www.rfc-editor.org/rfc/rfc7636.html)

2. **瀏覽器導向授權伺服器。**  
   SPA 導向授權伺服器的 `authorization endpoint`，通常以瀏覽器導覽或跳轉完成。請求大致包含：

   ```text
   response_type=code
   client_id=...
   redirect_uri=https://app.example.com/callback
   scope=...
   state=...
   code_challenge=...
   code_challenge_method=S256
   ```

   授權伺服器會核對已註冊的 `redirect_uri`，並在自己的網域處理使用者登入及授權。SPA 不會讀取或接收使用者在授權伺服器輸入的密碼。

3. **授權伺服器把瀏覽器導回 SPA。**  
   使用者同意後，授權伺服器把瀏覽器重新導向 `redirect_uri`，附上短效、一次性的 `code` 和原本的 `state`：

   ```text
   https://app.example.com/callback?code=...&state=...
   ```

   這裡傳回的是授權碼，還不是 access token。若使用者拒絕或登入失敗，回應會帶錯誤資訊，SPA 應結束這次登入並呈現錯誤。

4. **SPA 驗證回應並兌換授權碼。**  
   Callback 頁面先比對回傳的 `state` 與登入開始時儲存的值；不符就拒絕處理。通過後，SPA 將 `code` 和原先保存的 `code_verifier` 以 HTTPS `POST` 傳到授權伺服器的 `token endpoint`，並帶上 `grant_type=authorization_code`、`client_id` 與相同的 `redirect_uri`。SPA 不應傳送 `client_secret`，因為它無法安全保密。

5. **授權伺服器驗證 PKCE 並回傳 token。**  
   授權伺服器確認授權碼有效且未被兌換過，並驗證 client 與 redirect URI。它再對收到的 verifier 計算 `S256`，比對最初記錄的 challenge；符合才發出 token。若攻擊者只取得了授權碼，沒有 verifier，就不能兌換 token。〔RFC 9700〕(https://www.rfc-editor.org/rfc/rfc9700.html)

6. **SPA 使用 access token 呼叫 API。**  
   SPA 通常把 access token 放在 API 請求的 `Authorization: Bearer ...` header。資源伺服器（API）依 token 的有效性與權限決定是否回傳資料；access token 的格式可能是不透明字串，也可能是 JWT，SPA 不應假設它一定可自行解讀。

### 幾個容易混淆的地方

- **OAuth 2.0 處理授權，不等同登入身分驗證。** 如果需求是確認使用者身分，通常是在這個流程上使用 OpenID Connect：請求加上 `scope=openid`，並使用 `nonce` 綁定登入交易；收到 ID Token 後，須依 OIDC 規則驗證。OAuth access token 是給 API 使用的憑證，不應直接當作已驗證的登入身分。
- **`state`、PKCE、OIDC `nonce` 用途不同。** `state` 用來關聯請求與 callback，也常用於 CSRF 防護；PKCE 綁定授權碼與發起流程的 SPA 實例；`nonce` 用於 OIDC ID Token 的交易綁定。RFC 9700 指出，授權伺服器強制 PKCE 時，client 可依賴 PKCE 提供 CSRF 防護，但 `state` 仍常用來保存回跳路徑等前端狀態。〔RFC 9700〕(https://www.rfc-editor.org/rfc/rfc9700.html)
- **瀏覽器端 token 的風險主要在 XSS。** 瀏覽器上的 JavaScript 若能讀取 token，遭注入的惡意程式也可能讀取或代替使用者操作。避免把 token 寫入 URL、log 或不必要的持久儲存；採用哪種 token 儲存與更新方式，要依應用的威脅模型決定。若改由後端保存 token、以 `HttpOnly` cookie 維持 session，則是 BFF 架構，資料流會不同。瀏覽器應用的現行最佳實務另見〔RFC 10017〕(https://www.rfc-editor.org/rfc/rfc10017.html)。

參考：IETF RFC 7636、RFC 9700、RFC 10017；查閱日期：2026 年 12 月 4 日。