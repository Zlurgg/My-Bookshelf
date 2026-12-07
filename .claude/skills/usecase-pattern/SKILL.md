---
name: usecase-pattern
description: How to implement UseCases following Clean Architecture - interface, invoke operator, DI registration, testing
---

# UseCase Pattern

Read `docs/specs/patterns/usecase.md` before implementing; it is the source of truth and these key points are a summary.

Key points:
- Interface + `operator fun invoke()` for callable syntax
- VerbNoun naming (e.g., `GetBookUseCase`, `DeleteShelfUseCase`)
- One UseCase per business operation
- Must be main-safe (use appropriate dispatchers)
- Register in Koin with `singleOf(::UseCaseImpl).bind<UseCaseInterface>()`
- Aggregate a screen's UseCases in a data class (e.g., `BookcaseUseCases`) registered in the feature's `*Module.kt`
- Use `ErrorMapper.safeSuspendCall()` for error handling
- Test naming: `action - condition - expected result`
