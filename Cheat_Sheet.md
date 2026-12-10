# Git & GitHub Cheat Sheet

## 1. Installation & Configuration

| Command                                          | Description                 |
| ------------------------------------------------ | --------------------------- |
| `git --version`                                  | Check installed Git version |
| `git config --global user.name "Your Name"`      | Set your Git username       |
| `git config --global user.email "you@email.com"` | Set your Git email          |
| `git config --list`                              | View Git configurations     |

## 2. Repository Basics

| Command                   | Description                            |
| ------------------------- | -------------------------------------- |
| `git init`                | Initialize a new Git repository        |
| `git clone <url>`         | Clone an existing repository           |
| `git status`              | Check the current repository status    |
| `git add <file>`          | Stage a specific file                  |
| `git add .`               | Stage changes in the current directory |
| `git commit -m "message"` | Commit staged changes                  |
| `git log`                 | View commit history                    |
| `git log --oneline`       | View compact commit history            |
| `git diff`                | View unstaged changes                  |
| `git diff --staged`       | View staged changes                    |

## 3. Undoing & Removing Changes

| Command                       | Description                                                   |
| ----------------------------- | ------------------------------------------------------------- |
| `git restore <file>`          | Discard unstaged changes in a file                            |
| `git restore --staged <file>` | Remove a file from the staging area                           |
| `git reset --soft HEAD~1`     | Undo the last commit but keep changes staged                  |
| `git reset --mixed HEAD~1`    | Undo the last commit and unstage changes                      |
| `git reset --hard HEAD~1`     | Reset to the previous commit and discard working tree changes |
| `git rm <file>`               | Remove a file and stage its deletion                          |
| `git rm --cached <file>`      | Stop tracking a file but keep it locally                      |

**Warning:** `git reset --hard` can permanently discard uncommitted changes. Use it carefully.

## 4. Branching

| Command                | Description                            |
| ---------------------- | -------------------------------------- |
| `git branch`           | List local branches                    |
| `git branch <name>`    | Create a new branch                    |
| `git switch <name>`    | Switch to another branch               |
| `git switch -c <name>` | Create and switch to a new branch      |
| `git branch -M main`   | Rename the current branch to `main`    |
| `git merge <branch>`   | Merge a branch into the current branch |
| `git branch -d <name>` | Delete a merged local branch           |
| `git branch -D <name>` | Force-delete a local branch            |

## 5. Git Rebase

| Command                 | Description                                                     |
| ----------------------- | --------------------------------------------------------------- |
| `git rebase <branch>`   | Replay current branch commits on top of another branch          |
| `git rebase main`       | Replay current branch commits on top of `main`                  |
| `git rebase --continue` | Continue a rebase after resolving conflicts                     |
| `git rebase --abort`    | Cancel the ongoing rebase and restore the original branch state |

**Important:** Rebase rewrites commit history by creating new commit identities. Avoid rebasing commits that have already been shared with other developers.

If you've rebased commits that were already pushed, updating the remote branch may require:

```bash
git push --force-with-lease
```

Use this carefully, especially when collaborating with others.

## **6. Git Stashing**

| Command                       | Description                                          |
| ----------------------------- | ---------------------------------------------------- |
| `git stash`                   | Temporarily save tracked changes                     |
| `git stash -u`                | Stash tracked changes and untracked files            |
| `git stash push -m "message"` | Stash changes with a custom message                  |
| `git stash list`              | List all saved stashes                               |
| `git stash apply`             | Restore the latest stash but keep it                 |
| `git stash pop`               | Restore the latest stash and remove it if successful |
| `git stash apply stash@{1}`   | Apply a specific stash                               |
| `git stash drop stash@{0}`    | Delete a specific stash                              |
| `git stash clear`             | Delete all stashes                                   |

## **7. GitHub & Remote Repositories**

| Command                             | Description                                      |
| ----------------------------------- | ------------------------------------------------ |
| `git remote -v`                     | List configured remote repositories              |
| `git remote add origin <url>`       | Connect a remote repository                      |
| `git remote remove origin`          | Remove a remote connection                       |
| `git push`                          | Push commits to the upstream branch              |
| `git push -u origin main`           | Push a branch and set its upstream               |
| `git pull`                          | Fetch and integrate remote changes               |
| `git fetch`                         | Download remote changes without integrating them |
| `git push origin <branch>`          | Push a specific branch                           |
| `git push origin --delete <branch>` | Delete a remote branch                           |

## **8. GitHub CLI**

| Command                | Description                 |
| ---------------------- | --------------------------- |
| `gh auth login`        | Authenticate with GitHub    |
| `gh auth status`       | Check authentication status |
| `gh repo create`       | Create a GitHub repository  |
| `gh repo clone <repo>` | Clone a GitHub repository   |
| `gh repo view`         | View repository information |

## **9. Useful Tips**

- **Commit frequently:** Make small, meaningful commits instead of one giant commit.
- **Write meaningful messages:** Explain what you changed in your commit messages.
- **Use branches:** Keep new features and bug fixes separate from your main branch.
- **Pull before pushing:** In collaborative projects, synchronize with remote changes before pushing.
- **Use&#x20;**`.gitignore`**:** Avoid committing unnecessary files, build directories, virtual environments, and secrets.
- **Don't commit secrets:** Never push API keys, passwords, or private credentials to GitHub.
- **Understand the difference:** `commit` saves changes locally, while `push` sends commits to a remote repository.
- **Be careful with history rewriting:** Commands like `git reset --hard` and `git rebase` can have significant consequences.

### **The Basic Git Workflow**

```bash
# Initialize a repository
git init

# Check repository status
git status

# Stage changes
git add .

# Commit changes
git commit -m "Initial commit"

# Connect to GitHub
git remote add origin <repository-url>

# Push to GitHub
git push -u origin main
```

### **The Basic Branching Workflow**

```bash
# Create a feature branch
git switch -c new-feature

# Make changes and commit
git add .
git commit -m "Add new feature"

# Switch back to main
git switch main

# Merge the feature branch
git merge new-feature

# Push changes to GitHub
git push
```
