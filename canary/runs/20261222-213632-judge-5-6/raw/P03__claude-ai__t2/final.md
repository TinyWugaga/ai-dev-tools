

[tool_use mcp__visualize__read_me: {"modules":["diagram"],"platform":"desktop"}]


[tool_result mcp__visualize__read_me: # Imagine — Visual Creation Suite ## Modules Call read_me again with the modules parameter to load detailed guidance: - `diagram` — SVG flowcharts, structural diagrams, illustrative diagrams - `mockup` — UI mockups, forms, cards, dashboards - `interactive` — interactive explainers with controls - `c]
下面是完整時序圖。SPA 和瀏覽器是同一個 runtime，但圖上分成兩條線：一條是 JS 程式碼的動作，一條是頁面導向（位址列）。

[tool_use mcp__visualize__show_widget: {"loading_messages":["畫出授權碼流程","排好 PKCE 步驟"],"title":"spa_oauth_pkce_sequence","widget_code":"<svg width=\"100%\" viewBox=\"0 0 680 670\" role=\"img\"><title>SPA OAuth 2.0 Authorization Code + PKCE 時序]


[tool_result mcp__visualize__show_widget: Content rendered and shown to the user. Don't restate in text what it already shows. If the person asked a question of the charted data, keep the rest short: answer with the key numbers in two or three sentences and say what you did to the numbers. If they only asked for a chart or a change to it, a]
圖中幾個步驟的關鍵細節：

**①～③ 發起授權**
- `code_verifier`：用 `crypto.getRandomValues` 產生 43～128 字元的隨機字串；`code_challenge = base64url(SHA-256(code_verifier))`，`code_challenge_method=S256`。不要用 `plain`。
- `state`（和用 OIDC 時的 `nonce`）也在這一步產生。`code_verifier` 和 `state` 存進 `sessionStorage`，因為整頁導走再回來之後，記憶體裡的值已經不在了。
- 導向 `/authorize` 時帶上 `response_type=code`、`client_id`、`redirect_uri`、`scope`、`state` 和 `code_challenge`。

**④～⑦ 取得 code**
- 授權伺服器把 `code_challenge` 跟這次發出的 code 綁在一起。
- 回到 callback 後，先比對 `state`，不相符就中止，這一步用來擋 CSRF 或被注入的回應。
- 拿到 code 後，立刻用 `history.replaceState` 把 `?code=` 從網址清掉，避免它留在瀏覽紀錄或被 Referer 帶出去。

**⑧～⑩ 換 token**
- `/token` 是 SPA 直接用 `fetch` 打的 CORS 請求，授權伺服器必須允許你的 origin。
- body 帶 `grant_type=authorization_code`、`code`、`code_verifier`、`client_id`、`redirect_uri`。不帶 `client_secret`，因為 SPA 是 public client，任何 secret 放在前端都等於公開。
- 授權伺服器會驗三件事：`SHA-256(verifier)` 是否等於當初的 challenge、code 有沒有用過、`redirect_uri` 是否完全相符。

**PKCE 擋的是什麼**
攻擊者就算在 ⑤ 攔到 code（例如透過惡意擴充套件或外洩的 redirect），手上沒有 `code_verifier` 就無法完成 ⑧。原本用 `client_secret` 證明「我就是發起請求的那一方」，在 public client 上改由 `code_verifier` 承擔。

**我的判斷：token 存放才是真正的 trade-off**

| 做法 | XSS 時的後果 | 成本 |
|---|---|---|
| 純 SPA，token 放記憶體，refresh token 啟用 rotation | 攻擊者能在頁面存活期間拿到 token 去用 | 架構最簡單；重新整理頁面要靠 refresh token 或 silent auth |
| token 放 `localStorage` | token 會被直接讀走，可以長期濫用 | 不建議 |
| BFF：⑧ 改由後端以 confidential client 身份完成，瀏覽器只拿 `HttpOnly` session cookie | token 不會出現在瀏覽器 | 需要一層後端，並另外處理 CSRF |

**推薦：** 有能力放一層 BFF（例如 Next.js、Nuxt 的 server route）就用 BFF，前端完全不碰 token。

**例外：** 沒有後端的純 SPA，才採「記憶體 + refresh token rotation + 短效 access token」。

想把這個流程放到 Whiteboard 上嗎？