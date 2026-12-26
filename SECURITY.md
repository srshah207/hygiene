# Security policy

`hygiene` deletes files, so its safety model is its security model: it only
removes paths on a hardcoded allowlist, never follows symlinks, and never
uses the network.

## What counts as a security problem

- `hygiene` deletes, or can be tricked into deleting, anything outside its
  allowlist (for example through a symlink, junction, or crafted path).
- A cleanup or `compact-*` flow runs something with admin rights that the
  user did not ask for.
- A release binary does not match its published SHA256 checksum.

A cache that is safe to delete but missing from the list is a normal
[issue](https://github.com/srshah207/hygiene/issues), not a security problem.

## How to report

Please report privately through GitHub:
[Report a vulnerability](https://github.com/srshah207/hygiene/security/advisories/new).
Do not open a public issue.

Include the `hygiene --version` output, your Windows version, and the steps
to reproduce.

## Supported versions

Only the [latest release](https://github.com/srshah207/hygiene/releases/latest)
gets fixes.
