# Productivity Tracker

## Project Overview
Productivity Tracker is a Python-based task management application designed to help users organize, manage, and analyze their daily tasks.

The application allows users to add, view, update, delete, search, and mark tasks as completed. It also provides productivity analysis and visual charts to understand task completion and performance.

## Features

- Add new tasks with title, category, priority, and due date.
- View all existing tasks.
- Update task details.
- Delete tasks.
- Search tasks by title or category.
- Mark tasks as completed.
- Store task data using JSON.
- Generate productivity summaries and insights.
- Visualize task data using charts.
- Perform automated unit testing.

## Technologies Used

- Python
- Pandas
- Matplotlib
- JSON
- Unittest

## Project Structure

```text
productivity-tracker/
│
├── main.py
├── task_manager.py
├── storage.py
├── analysis.py
│
├── data/
│   └── tasks.json
│
├── charts/
│   ├── category_chart.png
│   ├── priority_chart.png
│   └── completion_trend.png
│
├── screenshots/
│
└── tests/
    ├── __init__.py
    └── test_tasks.py
```

## Installation

1. Install Python 3 on your computer.
2. Download or clone this repository.
3. Open the project folder in VS Code.
4. Install the required libraries:

```bash
pip install pandas matplotlib
```

## How to Run

### Run the Task Manager

```bash
python main.py
```

### Run Productivity Analysis

```bash
python analysis.py
```

### Run Unit Tests

```bash
python -m unittest tests.test_tasks -v
```

## Data Storage

All task records are stored in a JSON file located at:

`data/tasks.json`

The application automatically loads and saves task information.

## Testing

The project includes automated unit tests using Python's unittest framework.

The test cases cover:
- Task ID generation
- Date validation
- Task creation
- Input validation
- Finding tasks
- Updating tasks
- Deleting tasks
- Searching tasks
- Task completion status

## Output

The analysis module generates the following visualizations:

1. Tasks by Category
2. Task Distribution by Priority
3. Tasks Completed Per Day

Charts are saved in the `charts/` directory.

## Conclusion

The Productivity Tracker project demonstrates the practical implementation of Python programming, file handling, data analysis, data visualization, and automated testing.

It provides a simple and effective way to manage daily tasks and monitor productivity.