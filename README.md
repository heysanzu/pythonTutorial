![Thumbnail](cover.gif)

# Python Tutorial: Zero to Hero

Learn Python from your first `print()` to machine learning. Every topic is one folder with an explanation (`README.md`) and runnable code (`main.py`). Read it on GitHub, or use the website, which has an online Python IDE, diagrams and a news feed.

[![Website](https://img.shields.io/badge/Website-heysanzu.github.io%2FpythonTutorial-111111?style=for-the-badge)](https://heysanzu.github.io/pythonTutorial/)
[![Python](https://img.shields.io/badge/Python-3.10%2B-777777?style=for-the-badge)](https://www.python.org/)
[![Author](https://img.shields.io/badge/Author-%40heysanzu-333333?style=for-the-badge)](https://github.com/heysanzu)

---

## What is inside

| Folder | What you learn |
|--------|----------------|
| [`01-basics`](01-basics) | print, variables, input, operators, strings, conditions, loops |
| [`02-data-structures`](02-data-structures) | lists, tuples, sets, dictionaries, comprehensions, collections |
| [`03-functions`](03-functions) | functions, lambda, scope, closures, recursion |
| [`04-oop`](04-oop) | classes, inheritance, dunder methods, dataclasses |
| [`05-intermediate`](05-intermediate) | files, exceptions, modules, generators, decorators, regex, JSON, CSV, SQLite, logging |
| [`06-advanced`](06-advanced) | context managers, type hints, threads, asyncio, multiprocessing, testing, patterns, profiling |
| [`07-data-science`](07-data-science) | NumPy, Pandas, Matplotlib, data cleaning |
| [`08-machine-learning`](08-machine-learning) | regression, classification, clustering, evaluation, neural network, NLP, PCA, saving models |
| [`09-projects`](09-projects) | to-do app, guessing game, password generator, tic-tac-toe, expense tracker, quiz |
| [`10-algorithms`](10-algorithms) | binary search, linked list, stack and queue, graphs, dynamic programming, backtracking |
| [`11-practice`](11-practice) | 155 practice programs, the first ones published, new ones added daily |
| [`12-interview-questions`](12-interview-questions) | interview questions with answers and coding round problems |
| [`13-viva-questions`](13-viva-questions) | short viva questions for each part of the course |
| [`14-flowcharts`](14-flowcharts) | flowcharts with algorithm steps and code |
| [`15-design`](15-design) | UML, ER and sequence diagrams, SOLID, design patterns, system design |
| [`16-cheat-sheets`](16-cheat-sheets) | quick reference sheets: syntax, strings, collections, OOP, NumPy, pandas, scikit-learn, Git, Big O |
| `20` to `40` practice folders | **857 more practice programs** in 21 themed folders: geometry, science, money, unit conversions, number theory, strings, lists, dictionaries and sets, patterns, recursion, sorting and searching, data structures, matrices, dates, bit tricks, OOP, files and data, puzzles and dynamic programming, standard library, maths and statistics, encoding and ciphers |

The full list of topics is in [`COURSE.md`](COURSE.md), generated automatically.

## Website features

- **Python IDE** that runs in your browser, with syntax colours, input support and plots
- **Visualizer** that runs any program step by step: the current line, the call stack, variables, lists, dictionaries and sorting as moving bars
- **Cheat sheets** with search across all of them
- **App style navigation** on phones: a bottom bar with Home, Library, IDE and Cheats
- **Download** any code as a `.py` file or as an image card with the `@heysanzu` watermark
- **Diagrams** drawn from text, light and dark theme
- **News** from Python and machine learning sites, refreshed every few hours
- **Install as an app** on your phone or computer, with offline reading of lessons you have opened
- **Search friendly:** every lesson also has its own page, listed in a sitemap
- Fully responsive for mobile, tablet and desktop

## Run it yourself

```bash
git clone https://github.com/heysanzu/pythonTutorial.git
cd pythonTutorial
python -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
cd 01-basics/01-hello-world
python main.py
```

Go in order. Read the README, run the code, change it, break it, fix it. Data science and machine learning topics need the libraries in `requirements.txt`.

## How the repository works

```text
01-basics ... 15-design   course content, one folder per topic
queue/                    programs waiting to be published
scripts/                  build_manifest.py, build_seo.py, release.py, fetch_news.py, make_icons.py
docs/                     the website (HTML, CSS, JavaScript)
.github/workflows/        deploy, daily release and news updates
```

- **Daily programs:** every day at 03:30 UTC a workflow moves the next 10 folders from `queue/` into `11-practice/` and redeploys the site. If the queue runs low and the repository has an `ANTHROPIC_API_KEY` secret, `scripts/generate_daily.py` writes new programs first, tests each one (it must run, print something, and give the same output twice) and then adds them to the queue.
- **News:** a workflow refreshes `docs/news.json` every 6 hours.
- **Add your own program:** create `queue/NNN-name/` with a `README.md` (first line is the title) and a `main.py`. Details are in [`queue/README.md`](queue/README.md).

---

## Also by me: Sanzu

Sanzu is an Android app that combines Python notes with a built-in compiler, so you can study and practise offline.

**How to use:**
- `Download` the app and `Install` it (on Android, allow installation from `unknown sources` if needed).
- `Open` it and explore the `Python notes`, or use the `compiler`.
- Write your code in the editor, tap `Run`, and see the `output` instantly.

<p align="left">
  <img src="https://github.com/heysanzu/sanzu/raw/main/sanzu.gif" alt="Sanzu - Python notes & IDE for Android" width="100">
</p>

[![Download Sanzu](https://img.shields.io/badge/Download-Sanzu-grey?style=for-the-badge)](https://heysanzu.github.io/sanzu/)

---

Made by [@heysanzu](https://github.com/heysanzu)
