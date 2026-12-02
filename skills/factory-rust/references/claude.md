# Rust: full notes (for Claude builders)

## Errors
- Library code returns `Result<T, E>` with an error enum (or `anyhow` in binaries, following the crate); add context where a lower-level error loses meaning ("reading queue state at <path>").
- `unwrap`/`expect` only in tests, in `main` setup with a clear message, or for a proven invariant with a comment.
- Convert at boundaries (`From`, `map_err`); do not stringify errors early.

## Ownership and API shape
- Take `&str`, `&[T]`, `impl AsRef<Path>`; return owned data unless a borrow is natural. Avoid `Rc<RefCell<_>>` unless the design needs shared mutation.
- Make illegal states unrepresentable with enums; use newtypes for ids; derive `Debug`, `Clone`, `PartialEq` where cheap.

## Unsafe and FFI
- Default: none. Where needed, minimal scope, a `// SAFETY:` comment naming the invariant and who upholds it, and a test or `debug_assert!` for it.

## Async and I/O
- No blocking calls on the runtime; use `spawn_blocking` for files or CPU work. Do not hold `MutexGuard` across `.await`. Add timeouts and cancel on shutdown.
- Bound channels and queues; handle `Err` from sends.

## Tests and parity
- Unit tests next to code, integration tests in `tests/`; table-driven cases for parsers; use temp dirs.
- When Rust mirrors a Python component, keep a parity test: the same fixtures through both, comparing outputs, run in CI without the live system.

## Done
- `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, `cargo test` all clean; report the real results.
