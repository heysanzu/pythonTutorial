# Program queue

Programs waiting to be published. Every day the `Daily programs` workflow moves the next 10
folders (in name order) from here into `11-practice/`, refreshes the website list and redeploys.

## Add a program

Create a folder named `NNN-short-name` with a higher number than the last one:

```
queue/051-your-program/
    README.md    first line is the title: "# Your Program", then the problem and the idea
    main.py      runnable code
```

Keep programs self contained and deterministic (no waiting for `input()`), so they run in the browser IDE too.

## Run a release by hand

```
python scripts/release.py 10
```

Or open Actions > Daily programs > Run workflow on GitHub.
