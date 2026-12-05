# facebook/react 开放 Pull Request 报告

> 数据来源：GitHub REST API（`api.github.com/repos/facebook/react/pulls?state=open&sort=updated&direction=desc`）
> 抓取时间：2026-12-05 15:09（北京时间）
> 排序：按更新时间倒序

## 数据完整性说明

- **PR 列表**：共获取 75 条（按更新时间倒序的前 75 条；单页 100 条因网络限速下载超时，抢救回 75 条完整记录）。
- **变更规模**：其中 **53 条**已通过单 PR 详情接口补全（additions/deletions/changed_files），其余 22 条因 GitHub 未认证 API 速率限制（60 次/小时）暂缺，标注为「待补」。
- **自动补齐**：已设定时任务于 2026-12-05 19:15 自动补齐剩余 22 条并重新生成报告，届时本报告将更新为 75/75 完整版。
- 变更规模 = 新增行 / 删除行 / 涉及文件数。

## PR 清单（按更新时间倒序）

| # | PR | 标题 | 作者 | 变更规模 | 更新时间(UTC) |
|---|-----|------|------|----------|---------------|
| 38588 | [#38588](https://github.com/facebook/react/pull/38588) | Bump minimatch from 3.1.2 to 3.1.5 in /compiler/apps/playground | dependabot[bot] | +11 / -11 / 1文件 | 2026-12-05 06:32 |
| 38517 | [#38517](https://github.com/facebook/react/pull/38517) | [Fiber] Fix updates to a hidden tree being dropped or skipped | gaearon | +2280 / -42 / 9文件 | 2026-12-05 06:30 |
| 38578 | [#38578](https://github.com/facebook/react/pull/38578) | [Flight] Fix identity of a Map that is first sent as the value of a Promise | gaearon | +54 / -1 / 2文件 | 2026-12-05 06:27 |
| 38583 | [#38583](https://github.com/facebook/react/pull/38583) | [Flight] Fix items of an async iterable written with the keys of the Server Component | gaearon | +60 / -4 / 2文件 | 2026-12-05 06:27 |
| 38582 | [#38582](https://github.com/facebook/react/pull/38582) | [Flight] Fix key of a Server Component lost or leaked through a deduped value | gaearon | +113 / -2 / 2文件 | 2026-12-05 06:27 |
| 38580 | [#38580](https://github.com/facebook/react/pull/38580) | [Fiber] Fix body failing to hydrate after a lazy child of head suspends | gaearon | +65 / -3 / 3文件 | 2026-12-05 06:19 |
| 38573 | [#38573](https://github.com/facebook/react/pull/38573) | [Fiber] Fix hidden trees changing fragment refs and singletons | gaearon | +185 / -2 / 5文件 | 2026-12-05 06:19 |
| 38556 | [#38556](https://github.com/facebook/react/pull/38556) | [Fiber] Fix entanglement of transitions dispatched during a render | gaearon | +135 / -4 / 3文件 | 2026-12-05 06:19 |
| 38551 | [#38551](https://github.com/facebook/react/pull/38551) | [Fiber] Fix renders that wait for an image or a retry never finishing | gaearon | +369 / -13 / 6文件 | 2026-12-05 06:19 |
| 38547 | [#38547](https://github.com/facebook/react/pull/38547) | [Fiber] Fix context change missed by content that renders later | gaearon | +385 / -48 / 4文件 | 2026-12-05 06:19 |
| 38535 | [#38535](https://github.com/facebook/react/pull/38535) | [Fiber] Fix flags left over on a fiber that was not rendered being acted on | gaearon | +241 / -9 / 5文件 | 2026-12-05 06:19 |
| 38529 | [#38529](https://github.com/facebook/react/pull/38529) | [Fiber] Fix updates lost or rolled back after a component bails out | gaearon | +852 / -9 / 4文件 | 2026-12-05 06:19 |
| 38575 | [#38575](https://github.com/facebook/react/pull/38575) | [Fiber] Fix Activity hidden by the client render of a boundary that failed to hydrate | gaearon | +115 / -1 / 2文件 | 2026-12-05 06:19 |
| 38569 | [#38569](https://github.com/facebook/react/pull/38569) | [Fiber] Fix ViewTransition with Activity, nested ViewTransitions, and stopped transitions | gaearon | +448 / -9 / 5文件 | 2026-12-05 06:19 |
| 38566 | [#38566](https://github.com/facebook/react/pull/38566) | [Fiber] Fix update computed from a state that is not on the screen after a render phase update | gaearon | +82 / -0 / 2文件 | 2026-12-05 06:19 |
| 38565 | [#38565](https://github.com/facebook/react/pull/38565) | [Fiber] Fix update that errors once being blocked, or showing a fallback, because of a pending transition | gaearon | +188 / -2 / 2文件 | 2026-12-05 06:19 |
| 38564 | [#38564](https://github.com/facebook/react/pull/38564) | [Fiber] Fix optimistic updates dropped early or never reverted | gaearon | +122 / -3 / 2文件 | 2026-12-05 06:19 |
| 38577 | [#38577](https://github.com/facebook/react/pull/38577) | [Fiber] Fix dehydrated boundary in a hidden tree losing its server HTML | gaearon | +260 / -18 / 3文件 | 2026-12-05 06:19 |
| 38581 | [#38581](https://github.com/facebook/react/pull/38581) | [DOM] Encode arbitrary ViewTransition names as CSS identifiers | zhoubiao188 | +92 / -5 / 4文件 | 2026-12-05 05:51 |
| 38507 | [#38507](https://github.com/facebook/react/pull/38507) | [Flight] Fix stack overflow in the error for a value that cannot be serialized | gaearon | +67 / -4 / 3文件 | 2026-12-05 03:10 |
| 38563 | [#38563](https://github.com/facebook/react/pull/38563) | [Fiber][Fabric] Clone text instances when their text changes in persistent mode | hryhoriiK97 | +503 / -19 / 13文件 | 2026-12-05 01:49 |
| 35318 | [#35318](https://github.com/facebook/react/pull/35318) | Support `module.property.useHook()` in Fast Refresh | ArnaudBarre | +35 / -0 / 3文件 | 2026-12-05 00:20 |
| 38562 | [#38562](https://github.com/facebook/react/pull/38562) | [DOM] Dispatch popover toggle events on custom elements | raunakpandey1 | +32 / -33 / 2文件 | 2026-12-04 23:34 |
| 38560 | [#38560](https://github.com/facebook/react/pull/38560) | [DevTools] Use WeakMap for object keys in publicInstanceToDevToolsInstanceMap | Abbondanzo | +309 / -27 / 2文件 | 2026-12-04 22:54 |
| 38328 | [#38328](https://github.com/facebook/react/pull/38328) | [DOM] Handle submitters that lose their form owner | omerfarukgurbuz | +119 / -2 / 2文件 | 2026-12-04 22:08 |
| 38558 | [#38558](https://github.com/facebook/react/pull/38558) | [eslint-plugin-react-hooks] Report Hooks called in class static blocks | codexshiv01 | +119 / -1 / 2文件 | 2026-12-04 20:35 |
| 38557 | [#38557](https://github.com/facebook/react/pull/38557) |  Clear pending commit timers once a suspended commit goes through | codexshiv01 | +83 / -1 / 2文件 | 2026-12-04 20:08 |
| 37493 | [#37493](https://github.com/facebook/react/pull/37493) | oxc port: [correctness] support for loops without test expressions | wbinnssmith | +248 / -36 / 7文件 | 2026-12-04 20:08 |
| 37505 | [#37505](https://github.com/facebook/react/pull/37505) | oxc port: [correctness] preserve caught throw semantics | wbinnssmith | +606 / -33 / 15文件 | 2026-12-04 20:08 |
| 37506 | [#37506](https://github.com/facebook/react/pull/37506) | oxc port: [correctness] preserve tagged template semantics | wbinnssmith | +402 / -165 / 29文件 | 2026-12-04 20:08 |
| 37509 | [#37509](https://github.com/facebook/react/pull/37509) | oxc port: [correctness] support destructured context parameters | wbinnssmith | +246 / -36 / 9文件 | 2026-12-04 20:08 |
| 37511 | [#37511](https://github.com/facebook/react/pull/37511) | oxc port: [correctness] initialize named function expression bindings | wbinnssmith | +264 / -15 / 25文件 | 2026-12-04 20:08 |
| 37518 | [#37518](https://github.com/facebook/react/pull/37518) | [Compiler] Fix refs false positive for obj.prop passed to JSX ref attribute | rh0kzy | +117 / -0 / 3文件 | 2026-12-04 20:08 |
| 37519 | [#37519](https://github.com/facebook/react/pull/37519) | [DevTools] Fix inspect highlight overlay misalignment with CSS zoom | sleitor | +86 / -34 / 3文件 | 2026-12-04 20:08 |
| 38254 | [#38254](https://github.com/facebook/react/pull/38254) | [Float][Fizz] Support `dataAttributes` for `preinit` scripts and bootstrap scripts | lukesandberg | +502 / -22 / 8文件 | 2026-12-04 19:37 |
| 38549 | [#38549](https://github.com/facebook/react/pull/38549) | [compiler] Reference the global Symbol when it is shadowed | thegoddo | +415 / -56 / 11文件 | 2026-12-04 18:53 |
| 38255 | [#38255](https://github.com/facebook/react/pull/38255) | [DOM] Use Sets for the isAttributeNameSafe caches | lukesandberg | +6 / -8 / 1文件 | 2026-12-04 18:23 |
| 38555 | [#38555](https://github.com/facebook/react/pull/38555) | Add tests and implementation for parsing HOC names in context display… | jbnjs149 | +73 / -0 / 2文件 | 2026-12-04 17:46 |
| 38543 | [#38543](https://github.com/facebook/react/pull/38543) | [react-dom] Fix MediaStream sources passed to media elements | shashankrxj | +256 / -14 / 3文件 | 2026-12-04 15:24 |
| 38516 | [#38516](https://github.com/facebook/react/pull/38516) | Fix StrictMode effect replay for update-time mounts | Nandni17 | +239 / -10 / 2文件 | 2026-12-04 14:40 |
| 38509 | [#38509](https://github.com/facebook/react/pull/38509) | Preserve Fabric text instance identity across updates | javache | +236 / -21 / 10文件 | 2026-12-04 12:17 |
| 38448 | [#38448](https://github.com/facebook/react/pull/38448) | [eslint-plugin-react-hooks] Remove the comma along with an Effect Event dependency | pdobrowolski99 | +345 / -2 / 2文件 | 2026-12-04 11:36 |
| 38470 | [#38470](https://github.com/facebook/react/pull/38470) | Fix SimpleMemoComponent reconciliation behind distinct React.lazy wrappers | harshkumar3117-svg | +100 / -2 / 2文件 | 2026-12-04 10:19 |
| 38185 | [#38185](https://github.com/facebook/react/pull/38185) | [Flight] Fix dev component memory leak | RobertScholey98 | +278 / -16 / 4文件 | 2026-12-04 09:09 |
| 38110 | [#38110](https://github.com/facebook/react/pull/38110) | Extract RSC stream entry dedupe checks into DevToolsFiberSuspense | TheGeekyM | +142 / -22 / 3文件 | 2026-12-04 08:52 |
| 38109 | [#38109](https://github.com/facebook/react/pull/38109) | docs: fix SSR fixture development and production commands | MengqiLi0000 | +6 / -8 / 1文件 | 2026-12-04 01:41 |
| 37812 | [#37812](https://github.com/facebook/react/pull/37812) | Bail out of a commit whose passive effects flush renders the same root | Fran-web-dev | +88 / -0 / 2文件 | 2026-12-03 22:12 |
| 26254 | [#26254](https://github.com/facebook/react/pull/26254) | Add support for SyntheticKeyboardEvent `isComposing` | bhbs | +1 / -0 / 1文件 | 2026-12-03 22:09 |
| 37403 | [#37403](https://github.com/facebook/react/pull/37403) | [DOM] Register error event when hydrating <embed> | harjothkhara | +38 / -1 / 2文件 | 2026-12-03 20:09 |
| 37823 | [#37823](https://github.com/facebook/react/pull/37823) | [DevTools] Render the highlight overlay in the top layer | UditDewan | +16 / -0 / 1文件 | 2026-12-03 19:59 |
| 35870 | [#35870](https://github.com/facebook/react/pull/35870) | [compiler] Fix module-level 'use memo' not compiling in annotation mode | sleitor | +92 / -5 / 4文件 | 2026-12-03 17:09 |
| 37214 | [#37214](https://github.com/facebook/react/pull/37214) | [devtools] Fix crash in prepare-release version bump | SidiEyel | +1 / -1 / 1文件 | 2026-12-03 17:09 |
| 38399 | [#38399](https://github.com/facebook/react/pull/38399) | [Fiber] Propagate context into a dehydrated boundary on an early bailout | LouisCuvelier | +512 / -0 / 3文件 | 2026-12-03 12:48 |
| 38102 | [#38102](https://github.com/facebook/react/pull/38102) | Fix getNodeForCharacterOffset escaping its root | Huang-404-Q | 待补 | 2026-12-03 11:12 |
| 38540 | [#38540](https://github.com/facebook/react/pull/38540) | Fix render counter registration after updates | chandrasahith | 待补 | 2026-12-03 10:56 |
| 38539 | [#38539](https://github.com/facebook/react/pull/38539) | [Flight] Leave room for the stack of an Error with a large message and no frames | sleitor | 待补 | 2026-12-03 10:55 |
| 38231 | [#38231](https://github.com/facebook/react/pull/38231) | Skip redundant type and name writes for text inputs | smg99 | 待补 | 2026-12-03 04:11 |
| 38243 | [#38243](https://github.com/facebook/react/pull/38243) | [DOM] Avoid duplicate events from open shadow portals | smg99 | 待补 | 2026-12-03 04:11 |
| 38246 | [#38246](https://github.com/facebook/react/pull/38246) | [compiler] Compile every file when Babel reuses the Rust plugin | smg99 | 待补 | 2026-12-03 04:11 |
| 38244 | [#38244](https://github.com/facebook/react/pull/38244) | [compiler] Enable Fast Refresh cache resets in the Rust Babel plugin | smg99 | 待补 | 2026-12-03 04:11 |
| 38245 | [#38245](https://github.com/facebook/react/pull/38245) | [compiler] Skip node_modules by default in the Rust Babel plugin | smg99 | 待补 | 2026-12-03 04:11 |
| 38248 | [#38248](https://github.com/facebook/react/pull/38248) | [DOM] Preserve the initial caret for uncontrolled autofocus text inputs | smg99 | 待补 | 2026-12-03 04:10 |
| 38250 | [#38250](https://github.com/facebook/react/pull/38250) | [DOM] Recover checkbox change events after native form reset | smg99 | 待补 | 2026-12-03 04:10 |
| 38247 | [#38247](https://github.com/facebook/react/pull/38247) | [compiler] Enable Reanimated types when detected by the Rust Babel plugin | smg99 | 待补 | 2026-12-03 04:10 |
| 38528 | [#38528](https://github.com/facebook/react/pull/38528) | [DOM] Restore display and margins after animating an inline ViewTransition with a block child | zhoubiao188 | 待补 | 2026-12-03 03:26 |
| 38525 | [#38525](https://github.com/facebook/react/pull/38525) | [Flight] Encode empty byte streams without an empty chunk | joyhsia | 待补 | 2026-12-03 02:12 |
| 38524 | [#38524](https://github.com/facebook/react/pull/38524) | fix(react-dom): read navigator.connection once in estimateBandwidth | Sakibpedia | 待补 | 2026-12-02 22:21 |
| 37347 | [#37347](https://github.com/facebook/react/pull/37347) | [compiler] Fix postfix member updates emitting the incremented value | abhijeet117 | 待补 | 2026-12-02 17:09 |
| 38511 | [#38511](https://github.com/facebook/react/pull/38511) | Fix stale Suspense handler after Activity hydration failure | himamshus06 | 待补 | 2026-12-02 15:12 |
| 37495 | [#37495](https://github.com/facebook/react/pull/37495) | oxc port: support BigInt object keys | wbinnssmith | 待补 | 2026-12-02 15:09 |
| 38508 | [#38508](https://github.com/facebook/react/pull/38508) | [Fizz] Drop a pending fallback once its boundary content flushes | Krrishkumar125 | 待补 | 2026-12-02 13:45 |
| 37430 | [#37430](https://github.com/facebook/react/pull/37430) | [Fizz] Avoid duplicate props copy | OskarEichler | 待补 | 2026-12-02 13:10 |
| 37434 | [#37434](https://github.com/facebook/react/pull/37434) | [jsx] Warn when accessing an empty key prop | OskarEichler | 待补 | 2026-12-02 13:10 |
| 38299 | [#38299](https://github.com/facebook/react/pull/38299) | [ci] Run the Flight fuzz tests with random seeds on a schedule | gaearon | 待补 | 2026-12-02 12:34 |
| 38298 | [#38298](https://github.com/facebook/react/pull/38298) | [Flight] Escape colons in reference paths | gaearon | 待补 | 2026-12-02 12:34 |

## 已补全变更规模的 24 条汇总

| PR | 标题 | 作者 | +行 | -行 | 文件数 | 提交数 |
|----|------|------|-----|-----|--------|--------|
| [#38588](https://github.com/facebook/react/pull/38588) | Bump minimatch from 3.1.2 to 3.1.5 in /compiler/apps/playground | dependabot[bot] | 11 | 11 | 1 | 1 |
| [#38517](https://github.com/facebook/react/pull/38517) | [Fiber] Fix updates to a hidden tree being dropped or skipped | gaearon | 2280 | 42 | 9 | 2 |
| [#38578](https://github.com/facebook/react/pull/38578) | [Flight] Fix identity of a Map that is first sent as the value of a Promise | gaearon | 54 | 1 | 2 | 2 |
| [#38583](https://github.com/facebook/react/pull/38583) | [Flight] Fix items of an async iterable written with the keys of the Server Component | gaearon | 60 | 4 | 2 | 2 |
| [#38582](https://github.com/facebook/react/pull/38582) | [Flight] Fix key of a Server Component lost or leaked through a deduped value | gaearon | 113 | 2 | 2 | 2 |
| [#38580](https://github.com/facebook/react/pull/38580) | [Fiber] Fix body failing to hydrate after a lazy child of head suspends | gaearon | 65 | 3 | 3 | 2 |
| [#38573](https://github.com/facebook/react/pull/38573) | [Fiber] Fix hidden trees changing fragment refs and singletons | gaearon | 185 | 2 | 5 | 2 |
| [#38556](https://github.com/facebook/react/pull/38556) | [Fiber] Fix entanglement of transitions dispatched during a render | gaearon | 135 | 4 | 3 | 2 |
| [#38551](https://github.com/facebook/react/pull/38551) | [Fiber] Fix renders that wait for an image or a retry never finishing | gaearon | 369 | 13 | 6 | 2 |
| [#38547](https://github.com/facebook/react/pull/38547) | [Fiber] Fix context change missed by content that renders later | gaearon | 385 | 48 | 4 | 2 |
| [#38535](https://github.com/facebook/react/pull/38535) | [Fiber] Fix flags left over on a fiber that was not rendered being acted on | gaearon | 241 | 9 | 5 | 2 |
| [#38529](https://github.com/facebook/react/pull/38529) | [Fiber] Fix updates lost or rolled back after a component bails out | gaearon | 852 | 9 | 4 | 2 |
| [#38575](https://github.com/facebook/react/pull/38575) | [Fiber] Fix Activity hidden by the client render of a boundary that failed to hydrate | gaearon | 115 | 1 | 2 | 2 |
| [#38569](https://github.com/facebook/react/pull/38569) | [Fiber] Fix ViewTransition with Activity, nested ViewTransitions, and stopped transitions | gaearon | 448 | 9 | 5 | 2 |
| [#38566](https://github.com/facebook/react/pull/38566) | [Fiber] Fix update computed from a state that is not on the screen after a render phase update | gaearon | 82 | 0 | 2 | 2 |
| [#38565](https://github.com/facebook/react/pull/38565) | [Fiber] Fix update that errors once being blocked, or showing a fallback, because of a pending transition | gaearon | 188 | 2 | 2 | 2 |
| [#38564](https://github.com/facebook/react/pull/38564) | [Fiber] Fix optimistic updates dropped early or never reverted | gaearon | 122 | 3 | 2 | 2 |
| [#38577](https://github.com/facebook/react/pull/38577) | [Fiber] Fix dehydrated boundary in a hidden tree losing its server HTML | gaearon | 260 | 18 | 3 | 2 |
| [#38581](https://github.com/facebook/react/pull/38581) | [DOM] Encode arbitrary ViewTransition names as CSS identifiers | zhoubiao188 | 92 | 5 | 4 | 1 |
| [#38507](https://github.com/facebook/react/pull/38507) | [Flight] Fix stack overflow in the error for a value that cannot be serialized | gaearon | 67 | 4 | 3 | 1 |
| [#38563](https://github.com/facebook/react/pull/38563) | [Fiber][Fabric] Clone text instances when their text changes in persistent mode | hryhoriiK97 | 503 | 19 | 13 | 1 |
| [#35318](https://github.com/facebook/react/pull/35318) | Support `module.property.useHook()` in Fast Refresh | ArnaudBarre | 35 | 0 | 3 | 1 |
| [#38562](https://github.com/facebook/react/pull/38562) | [DOM] Dispatch popover toggle events on custom elements | raunakpandey1 | 32 | 33 | 2 | 1 |
| [#38560](https://github.com/facebook/react/pull/38560) | [DevTools] Use WeakMap for object keys in publicInstanceToDevToolsInstanceMap | Abbondanzo | 309 | 27 | 2 | 1 |
| [#38328](https://github.com/facebook/react/pull/38328) | [DOM] Handle submitters that lose their form owner | omerfarukgurbuz | 119 | 2 | 2 | 1 |
| [#38558](https://github.com/facebook/react/pull/38558) | [eslint-plugin-react-hooks] Report Hooks called in class static blocks | codexshiv01 | 119 | 1 | 2 | 1 |
| [#38557](https://github.com/facebook/react/pull/38557) |  Clear pending commit timers once a suspended commit goes through | codexshiv01 | 83 | 1 | 2 | 1 |
| [#37493](https://github.com/facebook/react/pull/37493) | oxc port: [correctness] support for loops without test expressions | wbinnssmith | 248 | 36 | 7 | 1 |
| [#37505](https://github.com/facebook/react/pull/37505) | oxc port: [correctness] preserve caught throw semantics | wbinnssmith | 606 | 33 | 15 | 1 |
| [#37506](https://github.com/facebook/react/pull/37506) | oxc port: [correctness] preserve tagged template semantics | wbinnssmith | 402 | 165 | 29 | 3 |
| [#37509](https://github.com/facebook/react/pull/37509) | oxc port: [correctness] support destructured context parameters | wbinnssmith | 246 | 36 | 9 | 1 |
| [#37511](https://github.com/facebook/react/pull/37511) | oxc port: [correctness] initialize named function expression bindings | wbinnssmith | 264 | 15 | 25 | 1 |
| [#37518](https://github.com/facebook/react/pull/37518) | [Compiler] Fix refs false positive for obj.prop passed to JSX ref attribute | rh0kzy | 117 | 0 | 3 | 1 |
| [#37519](https://github.com/facebook/react/pull/37519) | [DevTools] Fix inspect highlight overlay misalignment with CSS zoom | sleitor | 86 | 34 | 3 | 1 |
| [#38254](https://github.com/facebook/react/pull/38254) | [Float][Fizz] Support `dataAttributes` for `preinit` scripts and bootstrap scripts | lukesandberg | 502 | 22 | 8 | 3 |
| [#38549](https://github.com/facebook/react/pull/38549) | [compiler] Reference the global Symbol when it is shadowed | thegoddo | 415 | 56 | 11 | 2 |
| [#38255](https://github.com/facebook/react/pull/38255) | [DOM] Use Sets for the isAttributeNameSafe caches | lukesandberg | 6 | 8 | 1 | 2 |
| [#38555](https://github.com/facebook/react/pull/38555) | Add tests and implementation for parsing HOC names in context display… | jbnjs149 | 73 | 0 | 2 | 2 |
| [#38543](https://github.com/facebook/react/pull/38543) | [react-dom] Fix MediaStream sources passed to media elements | shashankrxj | 256 | 14 | 3 | 3 |
| [#38516](https://github.com/facebook/react/pull/38516) | Fix StrictMode effect replay for update-time mounts | Nandni17 | 239 | 10 | 2 | 1 |
| [#38509](https://github.com/facebook/react/pull/38509) | Preserve Fabric text instance identity across updates | javache | 236 | 21 | 10 | 5 |
| [#38448](https://github.com/facebook/react/pull/38448) | [eslint-plugin-react-hooks] Remove the comma along with an Effect Event dependency | pdobrowolski99 | 345 | 2 | 2 | 2 |
| [#38470](https://github.com/facebook/react/pull/38470) | Fix SimpleMemoComponent reconciliation behind distinct React.lazy wrappers | harshkumar3117-svg | 100 | 2 | 2 | 3 |
| [#38185](https://github.com/facebook/react/pull/38185) | [Flight] Fix dev component memory leak | RobertScholey98 | 278 | 16 | 4 | 17 |
| [#38110](https://github.com/facebook/react/pull/38110) | Extract RSC stream entry dedupe checks into DevToolsFiberSuspense | TheGeekyM | 142 | 22 | 3 | 1 |
| [#38109](https://github.com/facebook/react/pull/38109) | docs: fix SSR fixture development and production commands | MengqiLi0000 | 6 | 8 | 1 | 1 |
| [#37812](https://github.com/facebook/react/pull/37812) | Bail out of a commit whose passive effects flush renders the same root | Fran-web-dev | 88 | 0 | 2 | 4 |
| [#26254](https://github.com/facebook/react/pull/26254) | Add support for SyntheticKeyboardEvent `isComposing` | bhbs | 1 | 0 | 1 | 1 |
| [#37403](https://github.com/facebook/react/pull/37403) | [DOM] Register error event when hydrating <embed> | harjothkhara | 38 | 1 | 2 | 1 |
| [#37823](https://github.com/facebook/react/pull/37823) | [DevTools] Render the highlight overlay in the top layer | UditDewan | 16 | 0 | 1 | 2 |
| [#35870](https://github.com/facebook/react/pull/35870) | [compiler] Fix module-level 'use memo' not compiling in annotation mode | sleitor | 92 | 5 | 4 | 3 |
| [#37214](https://github.com/facebook/react/pull/37214) | [devtools] Fix crash in prepare-release version bump | SidiEyel | 1 | 1 | 1 | 1 |
| [#38399](https://github.com/facebook/react/pull/38399) | [Fiber] Propagate context into a dehydrated boundary on an early bailout | LouisCuvelier | 512 | 0 | 3 | 2 |

## 说明

- 作者中 `dependabot[bot]` 为依赖自动更新机器人，`gaearon` 为 React 核心开发者 Dan Abramov。
- 列表前几十条集中在 Fiber / Flight 相关修复，反映 React 当前开发重心。
- 变更规模为 PR 详情接口的权威数据（additions/deletions/changed_files）。
