---
name: ship-change
description: Finishes a change by running the checks CI runs, reviewing the diff, updating docs and changelog, and preparing the commit and, when asked, the pull request. Use when the user says the work is done or asks to finish, commit, push or open a pull request ("ship it", "open the PR", "terminei", "pode subir"). Not while the work is still in progress, and not for releases or deploys.
---

# Ship a change

The project's own rules win. If its instructions or a skill of its own say how to finish work, follow them and use these
steps only for what they leave out.

**What the user asked for sets how far you go.** "It's done" means check and prepare: stop before committing, show what is
ready and offer the next step. "Commit" ends at the commit. "Push" ends at the push. "Open the PR" includes commit and
push. Merging, releasing and deploying are separate requests.

## 1. Know what is being shipped

```sh
git status --short --branch --untracked-files=all
git diff <base>...HEAD   # commits of this branch
git diff --cached        # staged, maybe by the user
git diff                 # not staged
```

Read all of it, and open the new files, which no diff shows. Look for:

- files or changes that are not part of this work. They may belong to the user, so leave them out and mention them;
- debug code, commented-out code, secrets, personal data, generated files;
- behavior that changed without a test, and docs or examples that are now wrong;
- anything the user asked for that is missing.

Fix what belongs to this change. Update docs, and the changelog if the project keeps one.

## 2. Run the checks

If a pull request was asked for and the base moved, update the branch first, the way the project does. Stop at a conflict
in code you do not understand.

Run the checks CI runs: tests, lint, types, build. Find them in the CI configuration first, then in the project's
instructions, `Makefile`, `package.json` or similar. Leave out steps that publish, deploy or change something outside this
machine, and read a script before running it if this change touched it.

- Run each check once, on the final code. Run it again only if the code changed after it.
- A check counts as passed only if you saw it pass on this code.
- If one fails because of this change, fix it. Never skip, delete or weaken a test or a rule to make it pass.
- If it also fails without this change, say so with the evidence. Do not hide it or fix it here.
- If a check cannot run here, say which one and why.

Do not go on with a failure caused by this change, unless the user knows and asks you to.

## 3. Commit

Only when the user asked for a commit, a push or a pull request.

- On the default branch, create a branch first, unless the project commits there.
- Stage only this change, by file, or by part when a file also has other work. If the user already staged something else,
  or you cannot separate the two, stop and ask. Read `git diff --cached` before committing.
- Follow the message style in the project's history. Say what changed and why.

## 4. Push and open the pull request

Only when the user asked for it.

- Never force push unless the user asks for it by name.
- If the branch already has a pull request, update it instead of opening another.
- Use the project's template and rules. Without them, open a draft with:
  - **What changed and why**, short enough to read without the code;
  - **How it was checked**, with the commands and results, and a before and after when behavior changed;
  - **Risks**, what could break and how to undo it. Leave it out if there are none;
  - the issue it closes.
- Look at the CI result if it finishes soon. Otherwise say it is still running.

## 5. Report

Give the link or the commit, what was checked, what was not, and what was left out. Do not merge.
