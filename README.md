# Python Task Manager

Add, view, and delete tasks from a numbered menu in your terminal. The app uses only Python’s built-in features, so there are no packages to install.

**Tasks last for one session.** Exiting clears the list. Each new session starts empty.

## Quick start

You’ll need Python 3.6 or later. If you already have the repository, open its folder and skip the cloning step.

```bash
git clone https://github.com/adhilek29-byte/python-task-manager.git
cd python-task-manager
```

Run the app on Windows, including in Git Bash:

```bash
py main.py
```

On macOS or Linux, run `python3 main.py`. If `python` launches Python 3 on your system, `python main.py` works too.

## Using the menu

| Choice | Action | What happens |
| --- | --- | --- |
| `1` | Add | Enter a task. The app trims surrounding whitespace and rejects blank entries. |
| `2` | View | See the current tasks numbered from 1. |
| `3` | Delete | Enter the number shown beside a task. The app prints the deleted task’s name. |
| `4` | Exit | Close the app and clear the list. |

## Try it

1. Use option `1` twice to add `Review Python notes` and `Practice Git`.
2. Choose `2` to view the list.

   ```text
   1. Review Python notes
   2. Practice Git
   ```

3. Choose `3` and enter `0`. The app prints `Invalid task number!` and keeps both tasks.
4. Choose `3` again and enter `1`. The app prints `Deleted task: Review Python notes`.
5. Choose `2` again. The remaining task now appears as `1. Practice Git`.

Task numbers change after deletion. Check the current list before deleting another task.
