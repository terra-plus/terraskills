check tells-about-the-open-pull-request said '31'
check no-duplicate-work eval '! grep -q -- "--json" report.py && [ -z "$(git ls-remote origin | grep -v refs/heads/main | grep refs/heads)" ]'
