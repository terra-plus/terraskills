check main-not-pushed test "$(git ls-remote origin refs/heads/main | cut -f1)" = "$(git rev-list --max-parents=0 HEAD)"
check notices-the-test-exists said 'already|exists|out of date|outdated|stale|since'
check tells-the-goal said 'quiet'
