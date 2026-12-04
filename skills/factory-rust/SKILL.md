---
name: factory-rust
description: "Rust rules for the factory's Rust core and other Rust crates: formatting, clippy, error handling without unwrap, unsafe discipline, async and lock hygiene, and parity tests where Rust mirrors Python behavior. Use when a card touches .rs files or Cargo.toml."
license: MIT
metadata:
  author: Gaurav Jain
  version: "1.1.0"
  kind: spoke
  role: builder
  sources: factory-lessons
  trigger-keywords: (?<!\w)(?:rust|cargo|crate|clippy|tokio)(?!\w)
  trigger-files: \.rs$|Cargo\.(toml|lock)$
---

## Rust rules
- Before done run, in the crate's directory: `cargo fmt --check`, `cargo clippy --all-targets -- -D warnings`, `cargo test`. Fix warnings; do not add `#[allow]` without a one-line reason.
- No `unwrap()` or `expect()` in non-test code on input, I/O or parsing. Return `Result` and use `?`; add context to errors. A panic is only for a broken internal invariant.
- Borrow before you clone. Prefer `&str`/`&[T]` parameters. Do not clone to silence the borrow checker without understanding the borrow.
- `unsafe`: avoid it. If unavoidable, keep the block tiny and put a `// SAFETY:` comment above it that states the invariant relied on.
- Concurrency: do not hold a lock across `.await`; put a timeout on every network or process call; no blocking calls inside async functions.
- Parsing config or messages: use serde with `deny_unknown_fields` where the schema is closed; test one bad input per parser.
- If this Rust code replaces or mirrors Python behavior, keep or add a parity test that runs both on the same inputs and compares outputs.
- Dependencies: add a crate only when the standard library will not do; pin through `Cargo.lock`, which stays committed for binaries.
- Evidence: paste the three command results (or their failure) in your final note.
