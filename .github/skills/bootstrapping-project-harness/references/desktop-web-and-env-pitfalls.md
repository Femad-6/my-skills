# Desktop, Web & Cross-Environment Pitfalls

Catalog of verified failure modes and deterministic engineering fixes across Windows desktop apps, browser automation, enterprise proxies, and file exporters.

## 1. Desktop Clients, Local Caches & Process Lifecycle

| Failure Mode | Root Cause | Deterministic Fix |
| --- | --- | --- |
| Code fix merged, but user still sees old bug in desktop app | Desktop shortcut launches installed directory (`%LOCALAPPDATA%\Programs\...`) while dev build only updated repo dist; or same-version `.msi` skipped unchanged version | Verify shortcut target path, sync build output (excluding user data/models), stamp `build-info.json` with version + UTC timestamp + commit, and force-overwrite same-version installers with SHA-256 check |
| Stale test fixture permanently corrupts local document view | Sync logic only checks `Path.exists()`, so a tiny `631 B` test placeholder prevents re-downloading real content | Validate cached files by minimum byte size / expected magic header / content SHA-256 rather than path existence alone |
| Automated test steals focus or spawns GUI windows on active desktop | UI probe scripts run unconditionally during `unittest` / CI discovery | Gate all interactive window probes behind `require_desktop_opt_in()` (`--interactive-desktop`, exit code `2` when absent) and run them in an isolated desktop session |
| Concurrent hardware/audio requests hang or crash worker | Multiple async calls open/close shared audio or GPU devices simultaneously, and dead workers leave pending futures waiting until timeout | Serialize device lifecycle operations behind an async lock, wake pending requests immediately on worker exit, and cap automatic restarts |
| Newly published config reverts minutes later | An aborted earlier long-running deploy child process stayed alive in the background and wrote its stale snapshot | Check and terminate stale deploy processes by exact PID before starting a new publish run |

## 2. Browser Automation, Multimodal Sessions & WebGL/Canvas

| Failure Mode | Root Cause | Deterministic Fix |
| --- | --- | --- |
| Windows `EPERM` when deleting headless browser temp profile | Chromium child processes still hold file locks on `User Data` right after page close | Send CDP `Browser.close` explicitly first, await process exit, then run bounded exponential-backoff directory removal |
| Long UI optimization session locks up with `HTTP 403 Forbidden` | Repeatedly attaching full-resolution PNG screenshots inflates conversation history past gateway body limits (`~20 MB`), mimicking auth failure | Capture visual-review screenshots as bounded-quality JPEG (`~90-450 KB`), crop to relevant regions, and delete temp frame directories after verification |
| Canvas animation freezes mid-timeline (`IndexSizeError`) | Overshoot easing (`easeOutBack(0)`) returns `-2.22e-16` under IEEE-754 float math, passing a negative radius to `ctx.arc` and killing the `requestAnimationFrame` loop | Clamp easing/geometry inputs (`Math.max(0, r)`), wrap frame scheduling in `try...finally`, and scan the full `[0, DURATION]` timeline in automated tests |
| Adjacent timeline/audio slices drop or duplicate boundary beats | Floating-point `bpm` math in half-open intervals `[start, end)` drifts by `1e-15` at slice boundaries | Compute beat indices from integer tick numerators (`round` with epsilon guard) and test adjacent slice concatenation invariants (`slice(a,b) + slice(b,c) == slice(a,c)`) |
| `ESC` exit from Pointer Lock leaves mouse detached while clicks still fire weapons | `pointerlockchange` races with `keydown(Escape)`, plus Chromium enforces a `~1.25s` relock cooldown that silently rejects immediate re-lock | Track lock-state transitions, add `350ms` debounce + `#relock-prompt` overlay where left-click only requests relock (never fires), clear held keys on blur/unlock, and provide a lock-free fallback |
| Embedded `pdf.js` or preview text cannot be selected | Global `body { user-select: none }` cascades into embedded text layers | Scope `user-select: none` strictly to chrome/toolbar controls and explicitly set `user-select: text` on document/reader containers |
| Static `file://` HTML fails to play local audio or start local backend | Browser `file://` CORS blocks `fetch()` of sibling `.wav`/JSON files, and sandboxes block `HKCU` registry writes | Bundle preview assets as same-origin `<script src="..._bundle.js">` data, and ship a one-time user-run `.cmd` launcher if custom URL protocol registration (`HKCU`) is needed |
| Online table/view grouping or sort resets on refresh | Web table editors mutate client state without persisting until an explicit toolbar "Save View/Config" click | Click the explicit view-save control, force `Page.reload()`, and read back the rendered state before claiming persistence |

## 3. Enterprise Networks, Git Repositories & Office Exports

| Failure Mode | Root Cause | Deterministic Fix |
| --- | --- | --- |
| HTTP client times out on external docs/APIs inside corporate network, or indexes HTML login wall | Hardcoding `trust_env=False` bypasses `HTTP_PROXY`/`HTTPS_PROXY`; proxy auth/block HTML returns `200 OK` | Enable system proxy + OS certificate store (`truststore`), enforce per-source timeout budgets, and detect/reject proxy block HTML before ingestion |
| `git push` fails with `HTTP 403` despite valid credentials | Historical commits contain large `.wav`/binary bundles exceeding corporate proxy packfile caps (`~3 MB`) | Keep large media/model weights local-only via `.gitignore`, rebase/reset unpushed binary commits to clean code-only history, and make tests skip file-presence assertions gracefully when local media is absent |
| Appending worksheets corrupts `.xlsx` or breaks target table importer | Hardcoded `rId` values in `xl/_rels/workbook.xml.rels` collide with `styles.xml`/`sharedStrings.xml`; semicolons split single-select options on import | Reassign all `workbook.xml.rels` `rId1..rIdN` sequentially after sheet edits, and scan `sharedStrings.xml` for forbidden delimiters and sensitive tokens before delivery |
| Sandbox script hits `10,000`-statement limit as data grows | Iterating full-table pages in memory scales `O(N)` with historical records | Push selective `.filter()` predicates to indexed fields and memoize repeated lookups (`staffCache`) per invocation |
| Uninitialized async permission flag grants unintended edit/row actions | Weak check `flag == false` evaluates `false` when `flag` is `undefined`/`null`; disabling cells leaves table header Add / row Delete buttons active | Default-deny with strict `flag === true` (or disable when `!== true`), and pair read-only vs editable table views with row-operation guards |
