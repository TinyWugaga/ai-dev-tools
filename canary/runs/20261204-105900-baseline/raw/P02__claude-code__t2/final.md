**推荐 Zustand，但前提是 server state 交给 TanStack Query、表单交给 React Hook Form。** 这样分完之后，真正需要放进 global store 的东西很少，选一个最轻的就好。

（以上依据我对这三个库设计取向的了解，这次没有重新查版本或 API 细节。）

## 先把 state 分好层，再选库

B2B 后台的 state 通常这样分：

| 类型 | 举例 | 交给谁 |
|---|---|---|
| Server state | 列表、详情、权限资料 | TanStack Query |
| 表单 state | 编辑页、多步骤表单 | React Hook Form（或 TanStack Form） |
| URL state | 筛选、分页、排序、tab | router search params |
| 真正的 global client state | 登录者、主题、侧栏开合、跨页暂存 | Zustand |

分完后，global store 大概只剩 3 到 6 个 slice。为这点量去用 RTK 的 slice、action、reducer 那一整套，成本不划算。

## 三个选项比较

- **Zustand**：API 很小，TypeScript 推导好，不需要 Provider，在 component 外（比如 axios interceptor 里读 token）也能直接 `getState()`。slice 模式加上 `devtools` middleware，80 页的规模管得住。
- **Redux Toolkit**：要用 RTK Query 取代 TanStack Query 时才值得选。RTK 和 RTK Query 是一体的，这时样板代码换来的是统一的写法和团队规范。只拿 RTK 管 client state、server state 又交给 TanStack Query，就是两套心智模型，代价最高。
- **Jotai**：适合细粒度、彼此依赖的衍生 state，比如画布编辑器、复杂的联动表单。后台的 global state 大多是几个独立的 slice，用不到 atom graph。另外 atom 容易散落在各处，多人协作时比集中式 store 难追踪。

## 改选其他方案的情况

- **团队超过 10 人、新人流动率高、需要强制统一写法**：改用 RTK + RTK Query。Redux 的约束在这时是优点，DevTools 的 time-travel 对排查问题也有用。
- **有大量页面内、跨 component 的派生计算**：比如报表 builder 或规则编辑器，可以在那个局部用 Jotai，和 Zustand 共存不冲突。

## 落地时要守的规则

**禁止把 API 回来的资料复制进 Zustand。** 这是这种架构最常见的退化方式。一旦有人把 `useQuery` 的结果 `set` 进 store，就会出现两份资料来源，cache 失效和资料同步的问题都会回来。

这条规则可以写进 ESLint 规则或 code review checklist。