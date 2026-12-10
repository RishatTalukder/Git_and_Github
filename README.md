# Git and GitHub

A repository for learning Git & GitHub on YouTube.

This repository contains dummy files and directories for practicing Git and GitHub.

## Installation

On Windows, you can install Git from its [official website](https://git-scm.com/).

If you're using Linux, Git might already be installed on your system. If it isn't, you can install it using your distribution's package manager or download it from the same website.

Open your terminal and type:

```bash
git --version
```

If you see something like this:

![Git version output](images/README/image.png)

You're all good to go.

# What are Git and GitHub?

Git is a **distributed version control system**. Emphasis on _distributed_.

GitHub is a platform for hosting Git repositories.

Too much fancy lingo? Let me elaborate.

Git is basically a change-tracking tool. Not like a GPS, but more like a tracker for changes in your project.

Let's say you're making a tic-tac-toe game with three of your friends.

The game will have multiple files, and it wouldn't be a very smart idea for everyone to work on the same PC. So, you and your friends decide to code from your own laptops at home.

This is where Git comes in.

Since Git is distributed, each of you can have a complete copy of the repository, including its project history, on your own computer. You don't need an internet connection to make commits or work on your local copy.

If you're writing the logic to check who wins the game, Git can keep track of the changes you make. If you break something, you can inspect an earlier commit and restore the parts you need.

But there's a catch: your laptop doesn't automatically know what your friends are doing on theirs.

That's where GitHub comes in.

GitHub is a hosting platform where you can put a copy of your Git repository online. When you finish the winning logic, you can push your commits to GitHub. Your friend can also push their commits.

But GitHub doesn't magically combine everyone's work. Git provides the tools to integrate changes, and GitHub provides a place where your team can share those changes, review them, and collaborate. If two people change the same part of a file, you may need to resolve a merge conflict.

So, Git helps you maintain the history of your project, while GitHub makes it easier to share that project and collaborate with other people.

# Setting up a Git Repository

> A Git repository contains your project's files and the history Git maintains for them.

If you've installed Git properly, create a new folder named whatever you want.

Inside that folder, create two or three files. I made:

- `test.txt`
- `test.js`
- `test.py`

Let's assume this is your project folder. Open this folder in your terminal.

Git is primarily a command-line tool, so we'll use the terminal for now.

> Git also has graphical interfaces. If you use VS Code, it comes with a built-in Git interface in the sidebar called **Source Control**. We'll take a look at it later.

## Git Init

In your terminal, type:

```bash
git init
```

After running this command, you should see something like this:

![Git init output](images/README/image-1.png)

You might get overwhelmed, but the last line is the important one:

```text
Initialized empty Git repository in /home/username/Desktop/git_test/.git/
```

This is Git telling you, "Bro, this folder is mine now. I know where the project history will live."

After running this command, take a look inside your project folder. You'll see a hidden folder named `.git`.

This folder contains the internal information Git needs to maintain your repository, including its history and configuration. Don't manually edit or delete it unless you know what you're doing.

Whenever you initialize or clone a repository, Git creates this `.git` directory (or, in some worktree/submodule setups, a `.git` file that points to the actual Git directory).

## Git Status

Now, you might want to know what Git is actually seeing.

```bash
git status
```

After running this command, you'll see some useful information.

![Git status output](images/README/image-3.png)

The first line might say:

```text
On branch master
```

This tells you the name of the branch you're currently working on. Depending on your Git configuration, your first branch might instead be named `main`.

> A branch is a movable pointer to a line of development in your repository. You can use branches to work on new features or bug fixes without changing the branch you're using as your main line of development. We'll talk more about branches later.

The next line might say:

```text
No commits yet
```

That means you haven't saved any commits to this repository yet.

> A commit is a checkpoint in your project's history. It records the state of the files you've staged, along with information such as the author, date, and commit message. You can return to or inspect an earlier commit whenever you need to.

The final part might say:

```text
Untracked files:
  test.js
  test.py
  test.txt
```

These files exist in your project folder, but Git hasn't started tracking them yet. We'll use `git add` to tell Git which files we want to include in the next commit.

# Git Architecture

To understand how Git works, let's look at the different places your changes can be.

There are three main local areas, plus an optional remote repository:

1. The working directory.
2. The staging area.
3. The local repository.
4. The remote repository (optional).

### 1. Working directory

This is your project folder. It's where you create files, write code, delete things, and make changes.

### 2. Staging area

The staging area is where you prepare changes for your next commit.

You can choose exactly which changes you want to include in a commit. You don't have to commit every change you've made.

### 3. Local repository

This is where Git stores your commits and project history on your computer.

When you run `git commit`, Git creates a new commit from the content you've staged.

### 4. Remote repository

A remote repository is another copy of your repository hosted somewhere else, such as GitHub.

You can push your local commits to a remote repository and fetch other people's commits from it.

Here's how the usual flow looks:

```mermaid
flowchart LR
    A["Working directory<br/>Edit your files"] -->|"git add"| B["Staging area<br/>Prepare changes"]
    B -->|"git commit"| C["Local repository<br/>Save a commit"]
    C -->|"git push"| D["Remote repository<br/>Share your commits"]
    D -->|"git fetch / git pull"| C
```

Your normal workflow is:

- Make changes in the working directory.
- Stage the changes you want to save using `git add`.
- Commit those staged changes using `git commit`.
- Push your commits to GitHub when you want to share them or back them up.

# Git Config

Before making commits, you should set your name and email.

```bash
git config --global user.name "Your Name"
git config --global user.email "Your Email"
```

Git stores this information in your commits so that people can see who authored them.

The `--global` flag means these settings apply to all repositories for your current operating-system user. You can also configure a different name or email for an individual repository by running the commands without `--global` from inside that repository.

# Git Add

`git add` takes changes from your working directory and puts them in the staging area.

For example:

```bash
git add test.txt
```

Now, `test.txt` is staged and ready to be included in your next commit.

You can check that by typing:

```bash
git status
```

![Git add output](images/README/image-2.png)

As you can see, `test.txt` is now staged. The other files are still untracked.

You can also stage changes in the current directory and its subdirectories:

```bash
git add .
```

![Git add all output](images/README/image-4.png)

A small but important detail: `git add .` stages changes; it doesn't mean "track absolutely everything forever." Files matched by `.gitignore` are normally left out, and you can always choose individual files instead.

# Git Commit

A commit is the process of saving the staged changes to your local repository.

> Remember, `git commit` only includes the changes that are in the staging area. Changes you haven't staged won't be included.

We've staged all our files. Let's save them:

```bash
git commit -m "first commit"
```

When making a commit, you should write a message explaining what you changed. The `-m` flag lets you provide that message directly in the command.

After pressing Enter, you should see something like this:

![Git commit output](images/README/image-5.png)

You can see which files were included and the commit message you used.

Remember: a commit is a checkpoint in your project's history. You can create as many commits as you need. It's generally better to make commits that represent small, meaningful changes rather than saving months of work in one giant commit.

## Git Log

You can inspect the commits in your current branch by typing:

```bash
git log
```

![Git log output](images/README/image-6.png)

You'll see information about each commit, including its unique ID, author, date, and message.

I'll create a new file named `test.css` and commit it just to show you how useful `git log` can be.

![New file and commit](images/README/image-7.png)

Now run:

```bash
git log
```

![Git log with another commit](images/README/image-8.png)

> If you're stuck in this screen, just press `q` to exit.

There's a lot of information in the log. But when you have many commits, you might not need all of it every time.

You can use `git log --oneline` to get a compact summary:

```bash
git log --oneline
```

![Git log oneline output](images/README/image-9.png)

This shows a short commit ID and the commit message for each commit.

# Ignoring Files

Not every file in your project should be committed to Git.

For example, you usually don't want to commit:

- Python cache files.
- Virtual environments.
- Build output.
- Log files.
- Secret files containing API keys or passwords.

To ignore files, create a file named `.gitignore` in your project folder.

Inside it, write the file names, folders, or patterns you want Git to ignore.

For example:

```gitignore
# Python
__pycache__/
*.pyc
.venv/

# Environment variables and secrets
.env

# Logs
*.log

# Build output
dist/
```

Now Git will ignore matching **untracked** files when looking for changes to add.

One important thing: `.gitignore` does not automatically stop tracking files that have already been committed. If a file is already tracked and you want Git to stop tracking it while keeping it on your computer, use:

```bash
git rm --cached test.txt
```

This removes the file from Git's index (the staging/tracking area) but keeps the actual file in your working directory. You'll need to commit that removal. After that, if the file matches a `.gitignore` rule, Git will ignore it.

Now comes the part where you ask: "But where is GitHub?"

# GitHub

GitHub is a platform for hosting Git repositories. Think of it as a place where you can store your repository online, share it with other people, and collaborate.

You can do a lot of things with GitHub, but let's start with the basics.

First, create an account at [github.com](https://github.com/).

After logging in, you'll see something like this:

![GitHub home page](images/README/image-10.png)

Open the **Repositories** section from your profile menu.

You'll find an option to create a new repository. Give it a name and click **Create repository**.

That's it! You've created a GitHub repository.

You'll be redirected to a page with instructions for connecting an existing local repository:

![GitHub repository setup instructions](images/README/image-11.png)

We already have a local repository, so let's connect it to GitHub.

## Connecting your local repository to GitHub

Open your project folder in the terminal and type:

```bash
git remote add origin <your-repository-url>
```

Replace `<your-repository-url>` with the URL of your GitHub repository. You can copy it from the GitHub page.

This command adds a remote repository and gives it the name `origin`. `origin` is just a conventional name; you could use another name if you wanted.

You can check your configured remotes with:

```bash
git remote -v
```

Now, let's make sure our current branch is named `main`:

```bash
git branch -M main
```

The `-M` flag renames the current branch to `main`, even if a branch named `main` already exists. It doesn't create a second branch alongside `master`.

Many GitHub repositories use `main` as their default branch. You can use another name if you prefer, but we'll use `main` throughout this guide.

## Authenticating with GitHub

Before pushing your code, GitHub needs to know that you're allowed to access the repository.

You can authenticate using SSH keys, a personal access token, or GitHub CLI. For this tutorial, let's use the GitHub CLI because it makes authentication easier.

Install it first.

On Windows, you can use:

```powershell
winget install --id GitHub.cli
```

On Ubuntu, you can install the package with:

```bash
sudo apt install gh
```

For other operating systems or installation methods, check the [official GitHub CLI installation guide](https://github.com/cli/cli#installation).

Now run:

```bash
gh auth login
```

You'll be prompted with a few questions. A typical setup looks like this:

- Choose `GitHub.com`.
- Choose `HTTPS`.
- When asked whether you want to authenticate Git with your GitHub credentials, choose `Yes`.
- Choose to log in through a web browser.
- Follow the instructions shown in your terminal.
- If a one-time code is displayed, copy it and enter it in the browser page that opens.
- Authorize GitHub CLI.

Once the process is complete, GitHub CLI is authenticated and can configure Git to use that authentication method.

## Pushing your code to GitHub

Now we're ready to upload our local commits to GitHub.

```bash
git push -u origin main
```

Let's break that down:

- `git push` sends your local commits to a remote repository.
- `origin` is the name of the remote we configured earlier.
- `main` is the branch we're pushing.
- `-u` sets the upstream branch. This connects your local `main` branch to `origin/main`, so future pushes and pulls can usually be done with just `git push` and `git pull`.

And done!

Open your repository on GitHub. You should see your project files there.

From now on, you can make changes, stage them, and commit them locally. Whenever you want to share those commits with GitHub, run:

```bash
git push
```

Remember, committing and pushing are two different things. A commit saves your changes locally. A push sends your commits to the remote repository.

# Branching

Now that we understand commits, let's talk about one of Git's most useful features: **branching**.

Imagine you're building a website. Your `main` branch contains the version of the project that currently works.

Suddenly, you want to add a login system.

Would you start changing the main version of your project directly? You could, but what if you break something? What if the login system takes three days to finish?

You probably don't want half-finished code sitting in the version of your project that everyone else is using.

This is where branches come in.

## So, what is a branch?

A branch is basically an independent line of development.

You can create a new branch from your current branch and start making changes there. Your original branch stays where it is while you work on the new one.

Think of it like this:

```mermaid
gitGraph
    commit id: "Initial project"
    commit id: "Homepage"
    branch login-feature
    checkout login-feature
    commit id: "Login page"
    commit id: "Login logic"
    checkout main
    commit id: "Fix homepage"
```

In this example:

- `main` is our original branch.
- We created a new branch called `login-feature`.
- We added the login page and login logic on that branch.
- Meanwhile, `main` continued to receive its own changes.

The two branches now have different histories after the point where they split.

The important thing to understand is that a branch is not a completely separate copy of your entire project folder. Git branches are lightweight pointers to commits. When you switch branches, Git updates the files in your working directory to match the branch you're switching to.

## Creating a branch

Let's create a branch for our login feature.

```bash
git branch login-feature
```

This creates a new branch named `login-feature`.

But there's something important: **creating a branch does not automatically switch you to it.**

You can see all your local branches with:

```bash
git branch
```

The branch with an asterisk (`*`) is the branch you're currently on.

To switch to the new branch, run:

```bash
git switch login-feature
```

You can also create a branch and switch to it in one command:

```bash
git switch -c login-feature
```

This is the command you'll probably use most often when starting a new feature.

> Older tutorials often use `git checkout` for both creating and switching branches. It still works, but `git switch` is a more beginner-friendly command specifically for switching branches.

## Working on a branch

Now that we're on `login-feature`, let's make some changes.

Create a file named `login.py` and write some code in it.

Then stage and commit the changes:

```bash
git add login.py
git commit -m "Add login functionality"
```

That commit belongs to the branch you're currently on: `login-feature`.

Your `main` branch hasn't received this commit. If you switch back to `main`, the `login.py` file won't be there (assuming it wasn't already present on `main`).

```bash
git switch main
```

You can switch back whenever you want:

```bash
git switch login-feature
```

This is the whole point of branching: you can work on a feature without mixing its unfinished commits into your main line of development.

## How do branches come together?

Creating branches is useful, but eventually you'll want to bring your finished work back into `main`.

This process is called **merging**.

Let's say we have this situation:

```mermaid
gitGraph
    commit id: "Initial"
    commit id: "Homepage"
    branch login-feature
    checkout login-feature
    commit id: "Login page"
    commit id: "Login logic"
    checkout main
    commit id: "Update homepage"
```

Our login feature is ready, and we want to bring it into `main`.

First, switch to the branch that should receive the changes:

```bash
git switch main
```

Then merge the feature branch into it:

```bash
git merge login-feature
```

Notice the order: we switched to `main` first, then merged `login-feature`.

In plain English, we're telling Git:

"Take the changes from `login-feature` and integrate them into the branch I'm currently on."

If Git can combine the changes automatically, the merge will complete without any extra work.

The resulting history might look like this:

```mermaid
gitGraph
    commit id: "Initial"
    commit id: "Homepage"
    branch login-feature
    checkout login-feature
    commit id: "Login page"
    commit id: "Login logic"
    checkout main
    commit id: "Update homepage"
    merge login-feature id: "Merge login feature"
```

Now `main` contains the login feature as well.

Depending on the situation, Git may perform a fast-forward merge instead of creating a separate merge commit. The important part is that the feature branch's changes are now integrated into `main`.

## What about merge conflicts?

Sometimes two branches change the same part of the same file.

For example:

- You change the login button text to `Sign in` on `main`.
- Your friend changes that exact line to `Log in` on `login-feature`.

When Git tries to merge the branches, it may not know which version you intended to keep.

This is called a **merge conflict**.

Don't panic. A merge conflict doesn't mean your project is destroyed. It simply means Git needs you to decide how those changes should be combined.

Git will mark the conflicting section in the affected file. Open it, decide what the final code should look like, remove the conflict markers, and save the file.

Then stage the resolved file and complete the merge:

```bash
git add <resolved-file>
git commit
```

Git may provide a default merge commit message for you.

If you want to cancel a merge while it is still in progress, you can usually run:

```bash
git merge --abort
```

## A beginner-friendly branching workflow

You don't need a complicated branching strategy when you're starting out.

For a personal project or a small team, this simple workflow is enough:

1. Keep `main` as the branch containing the version of the project you want to keep stable.
2. Whenever you start a new feature or bug fix, create a separate branch.
3. Make changes and commit them on that branch.
4. Test your work.
5. Switch back to `main` and merge the feature branch.
6. Push the updated `main` branch to GitHub.

Here's the workflow visually:

```mermaid
flowchart TD
    A["Start with main"] --> B["Create a feature branch"]
    B --> C["Make changes"]
    C --> D["Stage and commit"]
    D --> E{"Feature finished and tested?"}
    E -->|"No"| C
    E -->|"Yes"| F["Switch back to main"]
    F --> G["Merge feature branch"]
    G --> H["Push main to GitHub"]
```

The commands for this workflow look like:

```bash
# Start from the main branch
git switch main

# Create a branch for your new feature
git switch -c add-login

# Make changes, then stage and commit them
git add .
git commit -m "Add login functionality"

# Once the feature is ready, return to main
git switch main

# Merge the feature into main
git merge add-login

# Push the updated main branch to GitHub
git push
```

You can delete the feature branch after merging if you don't need it anymore:

```bash
git branch -d add-login
```

This deletes the local branch, not the commits that are now part of `main`.

If you also pushed the feature branch to GitHub, you can delete the remote branch with:

```bash
git push origin --delete add-login
```

### A few commands worth remembering

| Command                     | What it does                                     |
| --------------------------- | ------------------------------------------------ |
| `git branch`                | Lists your local branches                        |
| `git branch <name>`         | Creates a branch                                 |
| `git switch <name>`         | Switches to a branch                             |
| `git switch -c <name>`      | Creates and switches to a branch                 |
| `git merge <name>`          | Merges the named branch into your current branch |
| `git branch -d <name>`      | Deletes a merged local branch                    |
| `git push -u origin <name>` | Pushes a branch and sets its upstream            |

One last thing: you don't need to create a new branch for every tiny change. Branches are most useful when you're working on a feature, bug fix, experiment, or any piece of work that you want to keep separate until it's ready.

For now, remember this simple idea:

**`main` is where your stable work lives. A feature branch is where you experiment and build something new. When it's ready, merge it back.**

# Git Stashing

Imagine you're working on a new feature on your `login-feature` branch. You've made a bunch of changes, but you're not ready to commit them yet.

Suddenly, your friend messages you:

"Hey, there's a critical bug on the main branch. Can you fix it right now?"

You try switching to `main`:

```bash
git switch main
```

But Git might refuse because switching branches could overwrite the uncommitted changes in your working directory.

So, what do you do? Do you make a commit even though your work isn't ready?

Nope. This is where **Git stash** comes in.

## What is Git stash?

Stashing lets you temporarily put away changes that you haven't committed yet. Git saves those changes in a stash and cleans up your working directory, allowing you to switch branches and work on something else.

Think of it as putting your unfinished work in a drawer so you can come back to it later.

Here's the basic idea:

```mermaid
flowchart TD
    A["Working directory<br/>Uncommitted changes"] -->|"git stash"| B["Stash<br/>Temporarily saved changes"]
    A --> C["Clean working directory"]
    C --> D["Switch branches / do other work"]
    D --> E["Return to your original branch"]
    B -->|"git stash pop"| F["Restore your changes"]
```

## Stashing your changes

Let's say you're on `login-feature` and you've modified `login.py`, but you don't want to commit those changes yet.

Simply run:

```bash
git stash
```

Git will save your tracked, uncommitted changes and clean them out of your working directory.

Now you can safely switch to another branch:

```bash
git switch main
```

You can fix that bug, commit your fix, and then return to your feature branch:

```bash
git switch login-feature
```

Your unfinished changes are still safely stored in the stash. You just need to bring them back.

## Restoring stashed changes

There are two commands worth knowing:

### 1. `git stash apply`

```bash
git stash apply
```

This restores the most recently stashed changes, but **keeps the stash entry**. You can apply it again later if you need to.

### 2. `git stash pop`

```bash
git stash pop
```

This restores the most recently stashed changes and removes that stash entry if the restoration succeeds.

So, what's the difference?

- `git stash apply`: Restore the changes, keep the stash.
- `git stash pop`: Restore the changes, remove the stash entry after a successful restore.

Most of the time, `git stash pop` is what you'll want when you're simply taking your work out of the drawer.

## What if I have multiple stashes?

You can stash changes multiple times. Git keeps a list of your stashes.

To see them, run:

```bash
git stash list
```

You'll see something similar to:

```text
stash@{0}: WIP on login-feature: ...
stash@{1}: WIP on main: ...
```

`stash@{0}` is the most recent stash. The number increases for older entries.

You can restore a specific stash by providing its reference:

```bash
git stash apply stash@{1}
```

Or remove a particular stash without applying it:

```bash
git stash drop stash@{1}
```

Be careful with `drop`: it deletes that stash entry.

## Giving your stash a name

If you're creating multiple stashes, the default messages can get confusing.

You can add a descriptive message when stashing:

```bash
git stash push -m "unfinished login form"
```

Now the stash list will show your message, making it easier to identify what you saved.

## What about untracked files?

By default, `git stash` saves changes to files Git already knows about. If you've created a brand-new, untracked file, it won't be included.

To stash untracked files as well, use:

```bash
git stash -u
```

Or, with a message:

```bash
git stash push -u -m "unfinished login feature"
```

The `-u` flag means `--include-untracked`.

## A few commands worth remembering

| Command                       | What it does                                           |
| ----------------------------- | ------------------------------------------------------ |
| `git stash`                   | Stashes changes to tracked files                       |
| `git stash -u`                | Stashes tracked changes and untracked files            |
| `git stash push -m "message"` | Stashes changes with a descriptive message             |
| `git stash list`              | Lists your saved stashes                               |
| `git stash apply`             | Restores the latest stash but keeps it                 |
| `git stash pop`               | Restores the latest stash and removes it if successful |
| `git stash drop`              | Removes a stash entry                                  |
| `git stash apply stash@{1}`   | Applies a specific stash                               |

One important thing to remember: **stashing is temporary storage, not a replacement for committing your work.** Your stashes are stored locally in your Git repository; they aren't pushed to GitHub like commits are.

So, if you have unfinished work and need to switch context quickly, stash it. When you're ready to continue, bring it back.

# Git Rebase

So far, we've seen how `git merge` allows us to combine changes from
different branches. But there's another way to do that: **Git Rebase**.

Rebasing is another method of integrating changes from one branch into
another. Instead of creating a merge commit, Git takes the commits from
your current branch and replays them on top of another branch.

## Understanding Rebase

Imagine you're working on a feature branch while someone else is making
changes to `main`.

Initially, your Git history might look something like this:

```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    branch feature
    commit id: "C"
    checkout main
    commit id: "D"
```

Here: - `A` and `B` are commits shared by both branches. - `C` is a
commit made on the `feature` branch. - `D` is a new commit made on the
`main` branch.

Suppose you want to bring the latest changes from `main` into your
`feature` branch. You can use `git rebase`.

First, switch to your feature branch:

```bash
git switch feature
```

Then run:

```bash
git rebase main
```

Git takes the commits from your `feature` branch that aren't present in
`main` and replays them on top of the latest commit from `main`.

The history will now look like this:

```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    commit id: "D"
    commit id: "C'"
```

Notice that `C'` represents a new commit containing the changes from the
original commit `C`. The changes are essentially the same, but the
commit has a new identity because Git created a new commit while
replaying it.

And that's the basic idea behind rebasing!

## Rebase vs Merge

Both `git merge` and `git rebase` help you integrate changes from
different branches, but they do it differently.

### Using Merge

When you merge one branch into another, Git combines their histories.

For example:

```bash
git switch feature
git merge main
```

If both branches have diverged, Git will generally create a new merge
commit to connect their histories.

The resulting history might look like this:

```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    branch feature
    commit id: "C"
    checkout main
    commit id: "D"
    checkout feature
    merge main id: "Merge"
```

Merge preserves the original commits and records the fact that two
branches were combined.

### Using Rebase

With rebase:

```bash
git switch feature
git rebase main
```

Git replays your feature branch's commits on top of the latest commit
from `main`.

The resulting history looks like this:

```mermaid
gitGraph
    commit id: "A"
    commit id: "B"
    commit id: "D"
    commit id: "C'"
```

This creates a more linear history without an additional merge commit.

### What's the Actual Difference?

| Git Merge                          | Git Rebase                                                        |
| ---------------------------------- | ----------------------------------------------------------------- |
| Combines two branch histories.     | Replays commits on top of another branch.                         |
| Preserves existing commits.        | Creates new commits with new identities for the replayed commits. |
| May create a merge commit.         | Does not create a merge commit for the rebase itself.             |
| Preserves the branching history.   | Produces a more linear history.                                   |
| Usually safer for shared branches. | Requires care when working with shared branches.                  |

Neither approach is universally better. They simply serve different
purposes.

## Handling Rebase Conflicts

Just like merging, rebasing can also produce conflicts.

For example, if both branches modify the same part of a file, Git might
not know which changes to keep. When that happens, Git pauses the rebase
and asks you to resolve the conflicts.

You can check the conflicted files using:

```bash
git status
```

After resolving the conflicts manually, stage the resolved files:

```bash
git add <file>
```

Then continue the rebase:

```bash
git rebase --continue
```

If you decide that you don't want to continue with the rebase, you can
cancel it:

```bash
git rebase --abort
```

Git will return your branch to the state it was in before the rebase
started.

## Important: Don't Rebase Shared Commits!

This is probably the most important thing to remember about rebasing.

Rebase rewrites commit history. That means the commits being replayed
receive new commit IDs.

If you've already pushed those commits to GitHub and someone else is
working with them, rebasing can cause problems for your collaborators.

For example, imagine you've pushed your feature branch and another
developer has based their work on your commits. If you rebase and
force-push your rewritten history, their local history may no longer
match the updated remote history.

As a beginner, follow this simple rule:

**Rebase your local, unpublished commits. Avoid rebasing commits that
other people may already be using.**

If you've rebased commits that were already pushed, updating the remote
branch may require a force push:

```bash
git push --force-with-lease
```

`--force-with-lease` is generally safer than `--force` because it checks
whether the remote branch has changed unexpectedly before overwriting
it. However, it can still overwrite other people's work if used
carelessly.

## So, When Should You Use Merge or Rebase?

- **Use merge** when you want to combine branches while preserving
  their original branching history. It's a good choice for integrating
  shared work.
- **Use rebase** when you want to update your local feature branch
  with the latest changes from another branch and keep the history
  linear.

For now, don't worry too much about choosing the perfect approach.
Understanding what each command does is more important than memorizing
when to use it.

And remember: `git merge` preserves history, while `git rebase` rewrites
the history of the commits being replayed.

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
