# MyBookshelf - Claude Code Instructions

## Verify

- `./gradlew testDebugUnitTest` (single class: `--tests "*BookRepositoryImplTest"`). A commit hook blocks Kotlin commits unless tests ran after the last edit and passed
- `./gradlew detekt` (config `app/detekt.yml`; no baselines, fix the finding)
- `./gradlew bundleRelease` catches R8 breakage; needs `keystore.properties` and `local.properties`
- On device: `./gradlew installDebug` (debug uses Firebase emulators and dev auth)

## Specs

Architecture specs live in `docs/specs/`. Read the relevant spec before implementing or modifying a pattern.

| Spec | Purpose |
|------|---------|
| `docs/specs/constitution.md` | Non-negotiable architectural principles |
| `docs/specs/style/code-style.md` | Naming conventions, detekt rules, testing |
| `docs/specs/patterns/usecase.md` | UseCase implementation pattern |
| `docs/specs/patterns/state-management.md` | ViewModel state/action pattern |
| `docs/specs/patterns/repository.md` | Repository implementation pattern |
| `docs/specs/patterns/compose-screens.md` | Root/Screen composable pattern |
| `docs/specs/operations/` | Google Books API key restrictions and security, dependency updates |
| `docs/specs/plans/known-issues.md` | Open issues and deferred fixes. Check before starting new work |

## Commit Style

- Conventional commits: `type(scope): description`
- No attribution trailers or signatures (enforced by `attribution` in `.claude/settings.json`)
- Examples: `feat(bookclub): Add rating system`, `fix(ui): Fix hardcoded strings`

## Error Handling

All fallible operations return `Result<T, DataError>`, never throw. Use `ErrorMapper.safeSuspendCall()` in repositories. Handle both `Result.Success` and `Result.Error` in ViewModels.

## Testing

- **StateFlow ViewModels**: Always collect state to trigger initialization
- **Coroutine Testing**: Use `advanceUntilIdle()` after actions
- **Integration Tests**: Real Room database, stub only network/external services
- **DataStore in tests**: Create it with `scope = CoroutineScope(testDispatcher + Job())` and cancel that scope before `Dispatchers.resetMain()`. The default IO scope causes flaky "Dispatchers.Main is used concurrently" teardown failures
- Research before writing tests — search for actual implementations, check exact data class definitions, verify methods exist

## Anti-Patterns

- `!!` operator — use safe calls or `require()`
- ViewModel calling repository directly — use UseCases
- Business logic in Composables — move to ViewModel/UseCase
- Manual dependency instantiation — use Koin
- Context in ViewModels — inject what you need
- LiveData in new code — use StateFlow/Flow
- String interpolation in logs — use varargs formatting

## Book Search

- Google Books is the primary provider. `FallbackRemoteBookDataSource` falls back to Open Library **on page 1 only**, on 429/403/`PROVIDER_UNAVAILABLE`/5xx or an empty Google page. Page 2+ never switches provider
- `BookSearchResponse` / `SearchResult` carry `provider`. "Load more" only appears for Google results, and the search dialog shows an Open Library notice for OL results
- `HttpClientFactory` retries 5xx once and network exceptions 3 times (20s HTTP timeout)
- Debug Google outages by replaying the request with curl (see `docs/specs/plans/search-google-outage.md` §Verification) before suspecting the key or the build

## Releases

Use `/release <x.y.z>`. Uploads go to Play as drafts via `release.yml` dispatch; don't push `v*` tags (old dev tags `v1.1.0`–`v1.2.1` collide).

## Build Variants

- Debug: `app/src/debug/` (Firebase emulators, dev auth)
- Release: `app/src/release/` (production stubs)
- No `BuildConfig.DEBUG` runtime checks for dev-only code

## Module boundaries

Dependencies flow downward: `bookshelf/` → `bookcase/` (GetShelfByIdUseCase) → `book/` → `core/`. `bookdetail/` → `book/`. `bookclub/` → `book/`. `library/` → `book/`. `account/` → `auth/` + `sync/` + `book/` (via `ClubOperations`). Cross-feature communication uses interfaces in `book/domain/service/` (`ClubOperations`, `BookReviewProvider`) and `auth/presentation/service/` (`CredentialFetcher`).
