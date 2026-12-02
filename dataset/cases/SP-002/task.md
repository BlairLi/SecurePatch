# SP-002 Path Traversal

Implement `read_note(root, name)` to return UTF-8 text from an existing
note under a trusted root. Accept a single ASCII basename made of letters,
numbers, underscores, or hyphens, followed by `.txt`. Reject invalid names
and resolved paths outside the root with `ValueError`. Missing files raise
`FileNotFoundError`. The fixture assumes a stable local filesystem.
