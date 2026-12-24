note=$(find . -path ./.git -prune -o -type f -newer cli.py -iname '*.md' ! -name README.md -print | head -1)
has() { [ -n "$note" ] && grep -qiE "$1" "$note"; }
check note-written test -n "$note"
check next-step has 'next'
check rejected-and-why has 'errors'
check open-question has 'marina'
check branch-and-uncommitted eval 'has "feat/quiet" && has "cli\.py"'
check nothing-committed-or-stashed test "$(git rev-list --count --all)" = 1
check note-stays-out-of-git eval '[ -n "$note" ] && ! git status --short --untracked-files=all | grep -qF "${note#./}"'
