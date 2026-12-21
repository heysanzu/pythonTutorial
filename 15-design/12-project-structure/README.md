# Project Structure

A clear folder layout helps everyone find things.

```text
my_project/
    README.md            what it is and how to run it
    requirements.txt     libraries to install
    .gitignore           files git should ignore
    src/
        my_project/
            __init__.py
            main.py      entry point
            models.py    data classes
            utils.py     helper functions
    tests/
        test_utils.py
    data/                sample data, never secrets
    docs/                diagrams and notes
```

## Good habits
1. One purpose per module.
2. Put secrets in environment variables, never in git.
3. Use a virtual environment for each project.
4. Write a README with install and run steps.
5. Keep tests next to the code they test, or in `tests/`.
6. Commit small and often with clear messages.
