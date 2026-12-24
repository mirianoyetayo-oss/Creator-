# Creator-

A small starter project for learning to code: a **weekly posting planner** for YouTube channels.

You write your video ideas in a simple list. The planner gives each idea a posting day and saves the plan as a table you can read on GitHub.

It's written in Python, uses nothing you need to install or pay for, and is short enough to read every line.

## What it does

1. It reads your ideas from `ideas.csv`.
2. It looks at which days each channel posts on. Right now that's Coin Chapters long videos on Tuesday and Friday, Coin Chapters Shorts on Monday, Wednesday and Saturday, and History's Bad Day on Sunday.
3. It fills those days in order, week after week, until every idea has a date.
4. It prints the plan and saves it to `schedule.md`.

## Run it in your browser (GitHub Codespaces)

A codespace is a computer in the cloud that opens in your browser. Python is already on it. Personal GitHub accounts get a free number of hours each month.

1. Open this repository on github.com.
2. Tap the green **Code** button, then the **Codespaces** tab, then **Create codespace on main**.
3. Wait for the editor to open. At the bottom there's a **Terminal** panel. If you don't see it, open the menu (☰) and pick **Terminal**, then **New Terminal**.
4. Type this and press Enter:

   ```
   python planner.py
   ```

5. To start the plan on a Monday you choose, type:

   ```
   python planner.py --start 2027-01-04
   ```

6. Open `schedule.md` from the file list on the left to see the plan as a table.

It works on a phone, but the screen is small. A tablet or computer is easier. When you're done, the codespace stops by itself after a while. You can also stop or delete it from the **Code** button, under **Codespaces**.

If you edit a file on github.com while a codespace is open, type `git pull` in the terminal to bring the change in.

## Run it on a computer

Install Python 3 from python.org, download this repository (**Code** button, then **Download ZIP**), open a terminal in that folder and type `python planner.py`. On a Mac, type `python3` instead of `python`.

## Check that it works

The file `test_planner.py` holds small checks, called tests. Run them with:

```
python -m unittest
```

If everything is fine, the last line says `OK`.

## What each part does

**`ideas.csv`** is your list of ideas. Each line has three parts, split by commas: the channel, the type (`long` or `short`) and the title. The first line names the columns. You can edit it on github.com by opening the file and tapping the pencil icon.

**`planner.py`** is the program. From top to bottom:

- The text in triple quotes at the top describes the program.
- The `import` lines bring in tools that come with Python: `csv` reads the ideas file, `datetime` works with dates and `argparse` reads options like `--start`.
- `POSTING_DAYS` is your posting plan. It's the part you'll most likely change.
- `read_ideas` opens `ideas.csv` and turns each line into an idea.
- `next_monday` works out the date of the next Monday.
- `make_schedule` is the heart of it. For each channel and type, it takes the matching ideas in order and gives each one the next free posting day, moving on a week when that week's days are used up.
- `find_unplanned` finds ideas for a channel or type that has no posting days, so nothing gets lost quietly.
- `write_markdown` saves the plan to `schedule.md` as one table per week.
- `main` ties it together: it reads your options, runs the steps above and prints the result.
- The last two lines run `main` when you type `python planner.py`.

**`test_planner.py`** checks the planner. Each `test_` function sets up a small example and checks the answer. For example, three long Coin Chapters ideas should land on a Tuesday, a Friday and the next Tuesday.

**`.gitignore`** tells Git not to save the files the planner makes each time it runs.

## Next steps to try

1. **Use your real ideas.** Replace the example lines in `ideas.csv` with your own, then run the planner again.

2. **Change the plan.** In `planner.py`, change the days in `POSTING_DAYS`, or add another channel inside the curly brackets, like this:

   ```python
   "War Trunk": {
       "long": ["Thursday"],
   },
   ```

   Then add a few `War Trunk,long,...` lines to `ideas.csv`. Run the tests again to check nothing broke.

3. **Work with an agent.** An AI agent is a program that is given a goal and works toward it in steps: it looks at what's there, decides what to do next, uses tools (like editing a file or running the tests), checks the result and repeats until it's done. When you ask Claude to change this project, Claude works as a coding agent in exactly that way. Try asking in your chat:

   > In my Creator- repo, make the planner also save the schedule as a CSV file I can open in Google Sheets, and add a test for it.

   Claude will read the code, make the change, run the tests and open a pull request. Read the pull request to see each step it took. Later, you can build a small agent of your own with the Claude API. That needs an API key and is billed by use, so it's a good step once you're comfortable with this project.
