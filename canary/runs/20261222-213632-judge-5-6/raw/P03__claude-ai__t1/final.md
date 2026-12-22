

[tool_use mcp__visualize__read_me: {"modules":["diagram"],"platform":"desktop"}]


[tool_result mcp__visualize__read_me]


[tool_use mcp__visualize__show_widget: {"loading_messages":["畫出三條生命線","排列授權導轉順序"],"title":"spa_oauth_pkce_sequence","widget_code":"<svg width=\"100%\" viewBox=\"0 0 680 600\" role=\"img\"><title>SPA OAuth 2.0 Authorization Code + PKCE 時序圖<]


[tool_result mcp__visualize__show_widget]
**前通道與後通道的分工**

步驟 2～6 走瀏覽器導轉（front channel）。這段經過網址列、history、Referer 和 proxy log，所以只傳不怕外洩的值：`code_challenge` 和 `state`。authorization code 也在這段曝光，但它單次有效、壽命短，而且沒有 `code_verifier` 就換不到 token。

步驟 8 和 10 是 SPA 直接 `fetch` 授權伺服器（back channel），`code_verifier` 只在這裡出現。因為這是跨源請求，授權伺服器必須對 SPA 的 origin 開放 `/token` 的 CORS。實作時漏掉這一點，症狀就是 token 請求被瀏覽器擋下。

**各步驟的關鍵細節**

- 步驟 1：`code_challenge = BASE64URL(SHA256(code_verifier))`。`code_verifier` 和 `state` 要存進 `sessionStorage`，因為整頁導轉後 JS 記憶體會被清空，回到 callback 時才拿得到。用完立刻刪除。
- 步驟 2：`code_challenge_method` 固定用 `S256`。`plain` 等於把 `code_verifier` 本身放進網址，PKCE 就失去作用。
- 步驟 7：`state` 不一致就中止流程，用來防 login CSRF（攻擊者讓你登入他的帳號）。如果走 OIDC，還要驗 `id_token` 裡的 `nonce`。
- 步驟 9：授權伺服器除了比對 challenge，還會檢查 code 是否只用過一次，以及 `redirect_uri` 是否和步驟 2 的完全相同（精確比對，不接受前綴或萬用字元）。
- 步驟 11：用 `h

[…此段 300 字在從瀏覽器傳回時被擴充套件的隱私過濾攔截，未取得…]

 解決不了 token 存放在瀏覽器的風險**

PKCE 只防 authorization code 被攔截。只要頁面有 XSS，惡意程式能直接以頁面身分呼叫 API，也能自己跑一次完整流程拿 token。所以把 token 放在記憶體、`sessionStorage` 或 `localStorage`，只是攻擊難度不同，都擋不住 XSS。

- **有自家後端（推薦）：** 改用 BFF。後端擔任 confidential client 去換 token，瀏覽器只拿 `HttpOnly`、`SameSite` 的 session cookie。token 完全不進 JS 能讀到的範圍。
- **純靜態 SPA、沒有後端：** 照上圖的流程做，再搭配短效 access token 和 refresh token rotation。授權伺服器支援 DPoP 的話，也一起綁上。

如果要在專案裡落地，可以告訴我用的是哪個授權伺服器或 SDK，我再對照它的實際參數和 CORS 設定。