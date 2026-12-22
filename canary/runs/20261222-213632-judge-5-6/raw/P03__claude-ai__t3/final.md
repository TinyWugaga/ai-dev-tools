我會用時序圖畫出完整流程，並附上每一步的安全重點。開始前先查一下瀏覽器端 OAuth 目前的規範狀態。

[tool_use WebSearch: {"mode":"standard","query":"OAuth 2.0 for Browser-Based Applications draft BFF status"}]



[tool_use mcp__visualize__read_me: {"modules":["diagram"],"platform":"desktop"}]


[tool_result mcp__visualize__read_me: # Imagine — Visual Creation Suite ## Modules Call read_me again with the modules parameter to load detailed guidance: - `diagram` — SVG flowcharts, structural diagrams, illustrative diagrams - `mockup` — UI mockups, forms, cards, dashboards - `interactive` — interactive explainers with controls - `c]

[tool_result WebSearch: draft ietf oauth browser based apps 20 https://www.ietf.org/archive/id/draft-ietf-oauth-browser-based-apps-20.txt datatracker.ietf.org https://datatracker.ietf.org/doc/draft-ietf-oauth-browser-based-apps/18/ datatracker.ietf.org https://datatracker.ietf.org/doc/draft-ietf-oauth-browser-based-apps/26]


[tool_use mcp__visualize__show_widget: {"loading_messages":["Generating the verifier","Hashing the challenge","Trading code for tokens"],"title":"spa_oauth_pkce_sequence","widget_code":"<svg width=\"100%\" viewBox=\"0 0 680 600\" role=\"im]


[tool_result mcp__visualize__show_widget: Content rendered and shown to the user. Don't restate in text what it already shows. If the person asked a question of the charted data, keep the rest short: answer with the key numbers in two or three sentences and say what you did to the numbers. If they only asked for a chart or a change to it, a]
| 步驟 | 實作重點 |
|---|---|
| 1 | `code_verifier` 用 `crypto.getRandomValues` 產生 43–128 字元的隨機字串。`code_challenge = BASE64URL(SHA256(verifier))`，`code_challenge_method` 固定用 `S256`，不要用 `plain`。verifier 和 state 放 `sessionStorage`，因為整頁 redirect 之後它們還得留著，而且只限同一個分頁。 |
| 2–3 | 用整頁導向，不要用 iframe 或 popup 的 hack。query 帶 `response_type=code`、`client_id`、`redirect_uri`、`scope`、`state`、`code_challenge`。 |
| 4 | 登入在授權伺服器自己的網域完成，SPA 完全碰不到帳密。登入 session 存在授權伺服器網域下的 cookie。 |
| 5–7 | state 不符就直接中止，這是防 CSRF／login injection 的關鍵。用 OIDC 的話，還要另外帶 `nonce`，並在 `id_token` 驗證它。拿到 code 後用 `history.replaceState` 把 URL 裡的 code 清掉。 |
| 8 | 這是 SPA 用 `fetch` 打的跨域請求，所以 token endpoint 必須開 CORS。body 不帶 `client_secret`，改帶 `code_verifier`。用完立刻刪掉 sessionStorage 裡的 verifier。 |
| 9 | 授權伺服器檢查 `SHA256(verifier)` 等於第 3 步收到的 challenge、code 只能用一次且效期很短、`redirect_uri` 完全一致。 |
| 10–11 | public client 的 refresh token 一定要做 rotation 或 sender-constraint（例如 DPoP）。access token 優先存在記憶體，不要放 `localStorage`。 |

PKCE 防得住 code 在 redirect 途中被攔截，防不了 XSS。如果攻擊者能在你的 origin 執行 JS，他可以自己跑一次完整流程把 token 拿走，token 存在記憶體也一樣。所以 IETF 的〈OAuth 2.0 for Browser-Based Applications〉有一章專門分析「惡意 JavaScript」這類威脅，章節標題寫的就是 The Threat of Malicious JavaScript。這份文件也收錄了 BFF 模式，它取代了原本 `draft-bertocci-oauth2-tmi-bff` 那份草案。

我的建議：有自己的後端、而且前後端同網域的話，用 BFF。後端當 confidential client 保管 token，瀏覽器只拿到 `HttpOnly` session cookie。純 SPA 的 PKCE 留給沒有後端可用的情況。

規範狀態（查閱日期 2026-12-05）：我查到的最新版本是 draft-26，日期 2025-12-04，狀態是已送 IESG 等待發布，目標是成為 BCP。我沒有查到它已經正式成為 RFC，這點不確定。