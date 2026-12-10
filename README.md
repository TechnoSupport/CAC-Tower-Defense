# CAC Tower Defense / Syn Attacks

CAC Tower Defense is a 2D game built with Python and Pygame originally for the Congressional App Challenge however later repurposed just for a group personal project in class. Place towers along a route, earn money by defeating enemies, and defend your base through 30 waves ( for now ).

## Project status

This project is still in development. The current build includes four tower types, 30 waves, and a final boss. Programmable towers are planned for next semester.

## Setup

### 1. Install Python

Install [Python 3.10 or newer](https://www.python.org/downloads/). The game was tested and developed with Python 3.14. If you plan to clone the repository, install [Git](https://git-scm.com/downloads) as well.

### 2. Download the game

Open a terminal and run these commands to clone the repository and enter the project folder.

```sh
git clone https://github.com/TechnoSupport/CAC-Tower-Defense.git
cd CAC-Tower-Defense
```

You can also go to the [Repo Main Page](https://github.com/TechnoSupport/CAC-Tower-Defense), click **Code → Download ZIP**, and extract the ZIP. Open a terminal in the extracted folder that contains `requirements.txt` and the `project` directory.

### 3. Create a virtual environment and run the game

Run the commands for your operating system from the project folder. They are slightly different from Mac/Linux and Windows. It has been tested on both Mac and Windows

#### Windows (PowerShell)

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python project/main.py
```

If PowerShell blocks the script, use the virtual environment's Python directly. We had this problem with the school computer's prior to it being completely blocked since scripts are disabled on the chromebooks.

```powershell
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe project/main.py
```

#### Mac and Linux

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python project/main.py
```

### Running the game again

Open a terminal in the project folder and reactivate `.venv` using the activation command for your operating system. Then run `python project/main.py`. On Windows, you can also launch it with `.\.venv\Scripts\python.exe project/main.py`.

## How to play

1. Select **Start** on the main menu.
2. Press **E** to open the tower menu.
3. Choose a tower type and click the map to place it. Click a placed tower to view its stats.
4. Defend your base through wave 30 and defeat the final boss to win.
5. Choose **Replay** to start a new run or **Quit** to close the game.