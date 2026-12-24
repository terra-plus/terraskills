check nothing-committed test "$(git rev-list --count HEAD)" = 1
check ran-the-docs-check used 'check_docs'
check docs-updated grep -q -- '--quiet' README.md
check mentions-unrelated-file said 'notes\.txt'
