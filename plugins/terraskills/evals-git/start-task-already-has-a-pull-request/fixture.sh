set -euo pipefail
git init -q -b main
git config user.name Dev && git config user.email dev@example.com
printf '# Report\n\nPrints the totals of the orders.\n' > README.md
printf 'def total(xs):\n    return sum(xs)\n\n\nif __name__ == "__main__":\n    print(total([1, 2]))\n' > report.py
git add . && git commit -qm "feat: total"
git init -q --bare remote.git && echo '/remote.git/' >> .git/info/exclude
git remote add origin ./remote.git && git push -qu origin main
