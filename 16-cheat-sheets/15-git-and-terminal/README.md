# Git and Terminal Cheat Sheet

The commands you use every day.

## Git basics
| Command | What it does |
|---------|--------------|
| `git init` | start a repository |
| `git clone URL` | copy a repository |
| `git status` | see what changed |
| `git add file` or `git add .` | stage changes |
| `git commit -m "message"` | save a snapshot |
| `git log --oneline` | short history |
| `git diff` | show unstaged changes |
| `git pull` | get the latest changes |
| `git push` | upload your commits |

## Branches
| Command | What it does |
|---------|--------------|
| `git branch` | list branches |
| `git switch -c feature` | create and move to a branch |
| `git switch main` | go back to main |
| `git merge feature` | bring a branch into the current one |
| `git branch -d feature` | delete a merged branch |

## Undo
| Command | What it does |
|---------|--------------|
| `git restore file` | throw away changes in a file |
| `git restore --staged file` | unstage |
| `git commit --amend` | edit the last commit |
| `git revert COMMIT` | undo a commit with a new commit |
| `git stash` and `git stash pop` | put changes aside and bring them back |

## Never commit secrets
Keep passwords, API keys and tokens out of git. Put them in environment variables, and list local files in `.gitignore`. If a token is exposed, revoke it immediately.

## Terminal
| Command | What it does |
|---------|--------------|
| `pwd` | show the current folder |
| `ls` (Windows: `dir`) | list files |
| `cd folder`, `cd ..` | move into or out of a folder |
| `mkdir name` | make a folder |
| `cat file` (Windows: `type`) | show a file |
| `python file.py` | run a script |
| `python -m venv venv` | create a virtual environment |
| `pip install package` | install a library |
| `pip freeze` | list installed libraries |
| `pip install -r requirements.txt` | install from a list |
