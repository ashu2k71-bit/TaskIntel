# TaskIntel
## Advanced Task Management and Productivity Analytics System

**Name:** Ashwani Singh
**Roll Number:** 2601730361

## Phase 1: Task Management Design and Planning

### Problem Statement
Managing multiple daily tasks manually makes it difficult to track deadlines, priorities and productivity. TaskIntel provides an integrated Python-based solution for managing tasks and analyzing productivity trends.

### Task Fields

| Field | Description |
|---|---|
| Task ID | Unique identification number |
| Task Name | Name of the task |
| Category | Classification of the task |
| Priority | High, Medium or Low |
| Created Date | Date of task creation |
| Due Date | Deadline of the task |
| Status | Pending or Completed |
| Completion Date | Date of task completion |

### Categories
- Academic
- Personal
- Work
- Learning

### Priority Rules
- High: Urgent and important tasks.
- Medium: Tasks requiring regular attention.
- Low: Tasks with flexible deadlines.

Tasks are arranged by priority and due date.
Pending tasks past their due date are identified as overdue.

### Storage Method
Task records will be stored in a CSV file named tasks.csv.
Records will be loaded when the application starts and saved after modifications.

### System Flow
1. Start the application.
2. Load existing task records.
3. Display the main menu.
4. Accept and validate user input.
5. Add, update, delete, search or display tasks.
6. Save modified records.
7. Analyze productivity using Pandas.
8. Generate charts using Matplotlib.
9. Exit the application.

### Expected Output
- Structured task records
- Total, completed, pending and overdue tasks
- Overall completion percentage
- Category-wise completion rate
- Priority-wise productivity analysis
- Daily, weekly and monthly completion trends
- Labelled productivity charts
- Appropriate error messages for invalid inputs


## Phase 2: Task Implementation and File Storage

TaskIntel is a menu-driven Python application that provides the following functionalities:

- Add Task
- Update Task
- Delete Task
- Search Task
- Display All Tasks
- Save and Load CSV Records

The application uses modular functions, input validation and priority-based task arrangement.

## Phase 3: Productivity Analysis and Visualization

Pandas is used to calculate productivity metrics, identify overdue tasks and analyze completion trends.

Matplotlib generates three labelled charts:

- Task Completion Status
- Category-wise Completion Rate
- Daily Task Completion Trend

### Results

| Metric | Result |
|---|---|
| Total Tasks | 8 |
| Completed Tasks | 5 |
| Pending Tasks | 3 |
| Overdue Tasks | 1 |
| Completion Rate | 62.50% |

The sample records demonstrate task completion patterns and pending workload.

## Phase 4: Testing and Exception Handling

The application includes testing for:

- Valid task creation
- Task modification
- Task deletion
- Task searching
- Empty task name
- Invalid menu choice
- Invalid priority
- Invalid date
- Leap year date
- Nonexistent task ID
- Empty records
- File handling errors

Actual testing evidence is available in test_output.txt.

## Phase 5: Final Demonstration

### Requirements

- Python 3
- Pandas
- Matplotlib

### Installation

Open the project folder in Terminal and execute:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install pandas matplotlib
```

### Execution

```bash
python main.py
```

### Main Menu

1. Add Task
2. Update Task
3. Delete Task
4. Search Task
5. Display All Tasks
6. Productivity Analysis
7. Generate Charts
8. Exit

### Project Files

- main.py - Python source code
- tasks.csv - Sample task records
- charts/ - Generated visualizations
- test_output.txt - Testing evidence
- demo_output.txt - Demonstration results
- README.md - Project documentation

## Conclusion

TaskIntel integrates task management, CSV file storage, productivity analysis, visualization and exception handling into a single Python application. It helps users organize tasks, monitor deadlines and understand productivity trends.
