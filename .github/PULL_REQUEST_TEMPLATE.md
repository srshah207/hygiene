## What this changes

<!-- One or two sentences. -->

## Safety

<!-- For a new or changed cleanup target: what rebuilds it, and what is the worst case if it is deleted? -->

## Checklist

- [ ] `cargo fmt`, `cargo clippy --all-targets` (no warnings) and `cargo test` pass
- [ ] The safety model is intact: allowlist only, no symlink following, no network
- [ ] README table and CHANGELOG are updated (for new or changed cleanup items)
