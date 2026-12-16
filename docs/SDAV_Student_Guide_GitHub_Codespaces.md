# SDAV Workshop --- Student Guide to GitHub Codespaces

Welcome to the **Statistical Data Analysis and Visualization (SDAV)
Workshop**.

This guide explains how to create your own copy (fork) of the SDAV workshop
repository, launch a GitHub Codespace from that fork, open the student
notebooks, run the Python cells, and save and submit your work.

You do **not** need to install Python, Jupyter Notebook, or the required
Python packages on your personal computer. GitHub Codespaces provides a
ready-to-use cloud development environment.

------------------------------------------------------------------------

## 1. What you need before starting

Please make sure you have:

1.  A computer with a modern web browser (Chrome, Edge, Firefox, or
    Safari).
2.  A stable internet connection.
3.  A GitHub account.
4.  Access to the public SDAV workshop repository.

Repository:

**https://github.com/chetanadhikary/sdav-workshop**

If you do not have a GitHub account, create one at:

https://github.com/signup

Use an account you can access throughout the workshop. Remember your
GitHub username and password.

> **Important:** GitHub may ask you to verify your email address or sign
> in again before creating a Codespace.

------------------------------------------------------------------------

## 2. Open the SDAV workshop repository

1. Open your web browser.
2. Visit the [SDAV Workshop repository](https://github.com/chetanadhikary/sdav-workshop).
3. Sign in to GitHub if prompted.
4. You should see the SDAV workshop repository.

The repository contains the student notebooks, datasets, Python source
files, and supporting learning material.

### Why must you fork the repository?

Before creating a Codespace, each student must **fork** the original
workshop repository.

A fork is your own GitHub copy of the workshop repository. You will use
your fork to work on the notebooks. This keeps your work separate from
the original repository maintained by the instructor.

Your fork will have an address similar to:

`https://github.com/YOUR_GITHUB_USERNAME/sdav-workshop`

Replace `YOUR_GITHUB_USERNAME` with your actual GitHub username.

### Create your fork

1. Make sure you are signed in to GitHub.
2. On the original SDAV Workshop repository page, click **Fork** near
   the top-right of the page.
3. On the **Create a new fork** page, select your own GitHub account as
   the **Owner**.
4. Keep the repository name as `sdav-workshop`.
5. You may keep the default branch (`main`).
6. Click **Create fork**.
7. Wait for GitHub to create your copy.

After the fork is created, GitHub should take you to your copy. Check
that the repository owner shown near the top is your GitHub username,
not `chetanadhikary`.

**Important:** Create your Codespace from your own fork, not from the
instructor's original repository. Do not create a fork of another
student's repository.

### Important folders

  -----------------------------------------------------------------------
  Folder                              What it contains
  ----------------------------------- -----------------------------------
  `student_notebooks/`                Notebooks that you should open,
                                      complete, and use for the workshop

  `datasets/`                         Datasets used by the case studies

  `src/`                              Supporting Python source code

  `scripts/`                          Supporting scripts, where provided

  `docs/`                             Student-facing exercises, concepts,
                                      and other shared learning material
  -----------------------------------------------------------------------

Use the notebooks in **`student_notebooks/`** for your practical work.

------------------------------------------------------------------------

## 3. Create your GitHub Codespace from your fork

A Codespace is a cloud-based development environment. It opens in your
browser and provides a code editor, terminal, Python environment, and
Jupyter notebook support.

First, make sure you are viewing **your fork**. The repository owner
shown on the page should be your GitHub username.

Follow these steps:

1. On your fork's repository page, click the green **Code** button.
2. Select the **Codespaces** tab.
3. Click **Create codespace on main**.
4. Wait while GitHub creates and configures your environment.

The first launch may take a few minutes. Please do not close the browser
tab while the environment is being created.

When setup is complete, the Codespaces editor will open. It looks
similar to Visual Studio Code. The workspace should show the repository
name `sdav-workshop`.

> **Important:** Check that you launched the Codespace from your own
> fork. Do not create it from the instructor's original repository or
> use another student's Codespace. Never share your GitHub password.

------------------------------------------------------------------------

## 4. Understand the Codespaces screen

You will generally see these areas:

-   **Explorer (left):** Displays the repository folders and files.
-   **Editor (centre):** Displays the notebook or Python file you open.
-   **Terminal (bottom):** Allows you to execute command-line
    instructions.
-   **Notebook toolbar:** Provides controls for running notebook cells
    and selecting a Python kernel.

If the Explorer is not visible, click the Explorer icon on the left
sidebar.

In the Explorer, expand the `student_notebooks` folder to see the
student notebooks.

------------------------------------------------------------------------

## 5. Open the student notebook for your case study

1.  In the Explorer, expand `student_notebooks`.
2.  Locate the notebook assigned to you.
3.  Double-click the `.ipynb` file to open it.

The workshop has six student notebooks:

  ------------------------------------------------------------------------------
  Case study                          Student notebook
  ----------------------------------- ------------------------------------------
  OE1 --- Spam Detection              `OE1_Spam_Detection_Student.ipynb`

  OE2 --- Manufacturing Quality       `OE2_Manufacturing_Student.ipynb`
  Control                             

  OE3 --- House Price Prediction      `OE3_House_Price_Student_Notebook.ipynb`

  OE4 --- Student Performance         `OE4_Analyse_Student_Performance.ipynb`
  Analysis                            

  OE5 --- Stock Market Return         `OE5_Stock_Market_Analysis.ipynb`
  Analysis                            

  OE6 --- COVID-19 Data Analysis      `OE6_COVID_Student_Workbook.ipynb`
  ------------------------------------------------------------------------------

Your instructor will tell you which case study to work on.

------------------------------------------------------------------------

## 6. Select the Python kernel

A Python kernel is the Python process that executes the notebook cells.

1.  Open your student notebook.
2.  Look at the top-right area of the notebook.
3.  If a kernel has not already been selected, click **Select Kernel**.
4.  Choose the available Python 3 environment (usually shown as **Python
    3**).
5.  Wait for the kernel to start.

The environment is configured for the workshop. You should not need to
create a virtual environment or install packages manually.

### Check that Python is working

Run this small test in a notebook code cell:

``` python
import sys
print(sys.version)
print("Python kernel is ready!")
```

You should see the Python version and the message:

``` text
Python kernel is ready!
```

If the notebook already has an initial environment-check cell, you may
use that instead.

------------------------------------------------------------------------

## 7. Run notebook cells

A Jupyter notebook contains two common types of cells:

-   **Markdown cells:** Explain concepts, instructions, questions, and
    interpretations. They are not Python code.
-   **Code cells:** Contain Python statements that you execute.

To run a code cell:

1.  Click inside the cell.
2.  Press **Shift + Enter**, or click the Run button shown for the cell.
3.  Wait for the output to appear below the cell.

The output may be text, a table, a graph, or a statistical result.

### Run the notebook in sequence

For your first run:

1.  Start from the first cell.
2.  Read the Markdown instructions.
3.  Run code cells in order.
4.  Complete the sections marked for students.
5.  Read the output before moving to the next section.

You can also use **Run All** from the notebook toolbar, but for learning
and debugging it is better to work through the notebook one section at a
time.

> **Important:** Notebook cells may depend on variables created by
> earlier cells. If you run cells out of order, you may see errors such
> as `NameError`. Restart the kernel and run the notebook from the
> beginning if the execution state becomes confusing.

------------------------------------------------------------------------

## 8. Complete the student activities

The student notebooks are designed as guided practical exercises.

You may find:

-   Explanations of the statistical concept.
-   Instructions describing the task.
-   Code cells that are already completed.
-   Code cells with TODO markers or incomplete sections.
-   Questions asking you to interpret a graph or statistical result.
-   Exercises and observations to record.

For every activity:

1.  Read the question carefully.
2.  Identify what the analysis is expected to determine.
3.  Complete the requested Python code.
4.  Execute the cell.
5.  Observe the output.
6.  Write your interpretation in the Markdown response area, where
    requested.

Do not simply copy code without understanding what it does. You should
be able to explain the statistical method, the result, and the
conclusion.

If you get an error, read the full error message. Check variable names,
spelling, indentation, column names, and whether the earlier cells have
been executed.

------------------------------------------------------------------------

## 9. Work with datasets

The repository includes datasets used by the case studies, wherever they
are provided.

The notebooks may refer to dataset files using relative paths. For
example:

``` python
import pandas as pd

df = pd.read_csv("../datasets/example.csv")
```

The exact path depends on the notebook and dataset. **Do not change a
working dataset path unless your instructor asks you to.**

If you see a `FileNotFoundError`:

1.  Check that you opened the notebook from the repository.
2.  Check the dataset folder and filename in the Explorer.
3.  Check the path used in the notebook.
4.  Check uppercase and lowercase letters in the filename.
5.  Ask your instructor for help if the file is not present.

Some datasets may be downloaded or prepared separately as instructed by
the faculty. Follow the instructions in the relevant notebook.

------------------------------------------------------------------------

## 10. Save your work

Codespaces runs in the cloud. Your notebook changes are stored in the
Codespace workspace, but you should still save your work regularly.

-   Press **Ctrl + S** on Windows/Linux or **Cmd + S** on macOS.
-   Look for the unsaved-change indicator on the notebook tab and make
    sure it disappears.
-   Do not rely only on the notebook's displayed output; save the
    notebook after completing activities.

### Important: Stop is not Delete

When you finish a session, you can stop your Codespace. Stopping it
preserves the workspace so you can continue later.

To stop it:

1.  Open the Command Palette using **Ctrl + Shift + P** (Windows/Linux)
    or **Cmd + Shift + P** (macOS).
2.  Search for **Codespaces: Stop Current Codespace**.
3.  Select the command.

You can also manage Codespaces at:

https://github.com/codespaces

When you return, open the same Codespace to continue.

**Do not choose Delete Codespace unless you intentionally want to remove
that cloud workspace.** Deleting a Codespace removes its uncommitted
workspace changes.

------------------------------------------------------------------------

## 11. Download a copy of your completed notebook

If your instructor asks you to submit a notebook file:

1.  Open the completed notebook.
2.  Use the notebook's **File** menu.
3.  Select **Download** or **Download as**.
4.  Choose **Notebook (.ipynb)**.
5.  Save the downloaded file to your computer.

The downloaded `.ipynb` file contains the notebook cells and, when
saved, their outputs.

Follow your instructor's instructions for naming and submitting the
file. Do not assume that saving a notebook in Codespaces automatically
submits it.

------------------------------------------------------------------------

## 12. Your fork, saving work, and submitting your notebook

Your Codespace is connected to **your fork** of the workshop repository.
When you edit and save a notebook, the changes are saved in the Codespace
workspace. They are not automatically uploaded to GitHub.

### Save changes to your fork (if instructed)

If your instructor asks you to keep your completed work in your GitHub
fork, you can publish your changes from the Codespaces terminal.

1. Save the notebook in the editor.
2. Open **Terminal → New Terminal**.
3. Check which files have changed:

   ```bash
   git status
   ```

4. Add the notebook you want to save. Replace the example path with
   the path to your own notebook:

   ```bash
   git add student_notebooks/your_notebook_name.ipynb
   ```

5. Commit your changes:

   ```bash
   git commit -m "Complete assigned SDAV case study"
   ```

6. Push the commit to **your fork**:

   ```bash
   git push origin main
   ```

The `origin` remote in a Codespace created from your fork should point
to your fork. If you are unsure, ask your instructor before pushing.

**Never push your work to the instructor's original repository.** Do
not change Git remotes or attempt to push to another student's repository.

### Submit your work

Pushing to your fork is not the same as submitting your assignment.
Follow the submission method and deadline announced by your instructor.
For example, the instructor may ask you to download the completed
`.ipynb` file and upload it to the class submission location.

If you are asked to download the notebook, follow Section 11.

Unless your instructor specifically requests a pull request, you do
not need to create one.

------------------------------------------------------------------------

## 13. Troubleshooting

### A. The Codespace is taking a long time to start

-   Wait a few minutes, especially on the first launch.
-   Check your internet connection.
-   Refresh the browser only if the page appears stuck.
-   If the problem continues, open the Codespaces page and check the
    workspace status.

### B. The notebook asks me to select a kernel

-   Click **Select Kernel**.
-   Choose the available **Python 3** environment.
-   Wait for the kernel to start.
-   Run the Python test in Section 6.

### C. `ModuleNotFoundError`

This means Python cannot find a package required by the code.

The workshop environment should already contain the required packages.
First:

1.  Confirm that you selected the Codespaces Python 3 kernel.
2.  Restart the kernel.
3.  Try running the notebook again from the beginning.

If the error remains, share the complete error message with your
instructor. Do not install random packages or change the environment
without guidance.

### D. `NameError`

A variable or function has not been defined in the current kernel
session.

-   Run the earlier cells that define it.
-   Check whether the variable name is spelled correctly.
-   If necessary, restart the kernel and run all cells from the
    beginning.

### E. `FileNotFoundError`

Python cannot locate a dataset or another file.

-   Confirm that you opened the notebook from the repository.
-   Check the filename and relative path.
-   Confirm that the dataset is included or has been downloaded as
    instructed.

### F. The notebook kernel has stopped or disconnected

-   Use the notebook toolbar to restart or reconnect the kernel.
-   Run the notebook cells again from the beginning.
-   If the Codespace itself has stopped, reopen it from
    https://github.com/codespaces.

### G. I cannot create a Codespace

-   Confirm that you are signed in to GitHub.
-   Check whether your GitHub account has Codespaces usage available.
-   If GitHub displays a quota, billing, or policy message, share that
    message with your instructor or follow the account guidance shown by
    GitHub.

------------------------------------------------------------------------

## 14. Good practices during the workshop

1.  Use your own GitHub account and Codespace.
2.  Open the notebook assigned by your instructor.
3.  Read the Markdown explanations before executing code.
4.  Run cells in sequence.
5.  Save your notebook frequently.
6.  Do not modify shared repository files outside your assigned student
    notebook.
7.  Do not share your GitHub password or access token.
8.  Do not store passwords, personal information, or confidential data
    in notebooks.
9.  Record your observations and interpretations in your own words.
10. Stop your Codespace when you finish working, rather than deleting
    it.

------------------------------------------------------------------------

## 15. Quick-start checklist

Use this checklist whenever you begin the workshop for the first time.

-   [ ] I have a GitHub account and can sign in.
-   [ ] I opened the original SDAV repository:
    https://github.com/chetanadhikary/sdav-workshop
-   [ ] I clicked **Fork** and created my own `sdav-workshop` repository.
-   [ ] I checked that my GitHub username is the owner of my fork.
-   [ ] I opened my fork and clicked **Code → Codespaces → Create codespace on main**.
-   [ ] The Codespace finished starting.
-   [ ] I opened the correct notebook under `student_notebooks/`.
-   [ ] I selected the Python 3 kernel.
-   [ ] I ran the Python environment test successfully.
-   [ ] I ran the first notebook cells and checked the outputs.
-   [ ] I know how to save my notebook.
-   [ ] I know how to stop and reopen my Codespace.
-   [ ] I understand that saving in Codespaces does not automatically submit my work.
-   [ ] I know the submission method specified by my instructor.

------------------------------------------------------------------------

## 16. Useful links

  -------------------------------------------------------------------------------------
  Resource                            Link
  ----------------------------------- -------------------------------------------------
  SDAV workshop repository            https://github.com/chetanadhikary/sdav-workshop

  GitHub sign-up                      https://github.com/signup

  Your Codespaces                     https://github.com/codespaces

  GitHub Codespaces documentation     https://docs.github.com/en/codespaces
  -------------------------------------------------------------------------------------

------------------------------------------------------------------------

## Final note

GitHub Codespaces provides the computing environment; the notebook
provides the learning activities.

The objective of this workshop is not merely to execute Python code. You
should understand:

-   Which statistical concept is being applied.
-   Why a particular statistical method is appropriate.
-   What the Python implementation is doing.
-   How to interpret the numerical results and visualizations.
-   What conclusions can---and cannot---be drawn from the analysis.

**Read, reason, implement, observe, and interpret. Enjoy the SDAV
workshop!**
