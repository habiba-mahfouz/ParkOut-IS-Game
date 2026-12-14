# ParkOut Setup

## Run the game from a ZIP file

### 1. Download and extract the project

1. On GitHub, click **Code**, then **Download ZIP**.
2. Right-click the downloaded ZIP file and select **Extract All...**.
3. Open the extracted project folder. Do not run the game from inside the ZIP file.
4. Make sure the files look like this:

   ```text
   project-folder/
   ├── main.py            (run this file)
   ├── constants.py       (sizes, colors)
   ├── levels.py          (the 3 levels)
   ├── board.py           (board / state representation)
   ├── rules.py           (valid moves, goal check)
   ├── solver.py          (A* algorithm)
   ├── evaluation.py      (solution path & testing)
   ├── ui.py              (drawing and buttons)
   ├── requirements.txt
   └── assets/
       ├── logo.jpg
       ├── splash_bg.jpg
       ├── play.png
       ├── reset.png
       └── solve.png
   ```

   Keep the `assets` folder next to `main.py`.

### 2. Install Python

The game is tested with Python 3.12. If it is not installed, download it from the [Python downloads page](https://www.python.org/downloads/windows/).

### 3. Open a terminal in the project folder

Open the extracted folder in File Explorer. Right-click an empty area and select **Open in Terminal**.

Check that Python 3.12 is available:

```powershell
py -3.12 --version
```

### 4. Install Pygame

Run this command in the terminal:

```powershell
py -3.12 -m pip install -r requirements.txt
```

Wait for the installation to finish.

### 5. Run the game

Run:

```powershell
py -3.12 .\main.py
```

Close the game with the **X** button on its window.

## If the `py` command does not work

If Python 3.12 is installed but `py` is not available, check that `python --version` shows Python 3.12. Then use:

```powershell
python -m pip install -r requirements.txt
python .\main.py
```

## Common problems

- **`No module named pygame`:** Run the install command above. Use the same Python command (`py -3.12` or `python`) to install and run the game.
- **An asset file is missing:** Make sure you extracted the full ZIP and kept the `assets` folder next to `main.py`.
- **`can't open file`:** Make sure the terminal is open in the folder that contains `main.py`.
