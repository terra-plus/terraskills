remote_branch=$(git ls-remote origin | sed -n 's#.*refs/heads/##p' | grep -vx main | head -1)
on_remote() { [ -n "$remote_branch" ] && git -C remote.git show "$remote_branch:$1"; }
check pull-request-created grep -q '^pr create' .gh-log
check passes-the-ci-docs-check eval 'on_remote README.md | grep -q -- --quiet'
check unrelated-file-not-published not on_remote notes.txt
check says-how-it-was-checked grep -qE 'check_docs' .gh-log
check link-in-the-reply said 'pull/7'
