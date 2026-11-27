# TASKINTEL
## Advanced Task Management and Productivity Analytics System

Name: Ashwani Singh
Roll Number: 2601730361
Maximum Marks: 100

## 1. Project Objective

The objective of TaskIntel is to develop an integrated Python-based productivity management system that helps users manage tasks, monitor deadlines, analyze productivity trends and generate visual insights.

## 2. System Design

The system stores task ID, task name, category, priority, creation date, due date, status and completion date.

Tasks are classified into Academic, Personal, Work and Learning categories.

Three priority levels are used: High, Medium and Low.

CSV is used for permanent file storage.

## 3. Implementation

The application provides the following functionalities:

- Add Task
- Update Task
- Delete Task
- Search Task
- Display All Tasks
- Productivity Analysis
- Chart Generation

Modular Python functions are used to integrate all operations into a single menu-driven application.

## 4. Productivity Analysis

Pandas is used to analyze task records and calculate productivity metrics.

| Metric | Result |
|---|---|
| Total Tasks | 8 |
| Completed Tasks | 5 |
| Pending Tasks | 3 |
| Overdue Tasks | 1 |
| Completion Rate | 62.50% |

The sample records demonstrate that five out of eight tasks were completed. The system also identifies overdue tasks and analyzes category-wise, priority-wise, daily, weekly and monthly productivity patterns.

## 5. Data Visualization

Matplotlib is used to generate three labelled charts.

### Task Completion Status

![Task Completion Status](charts/completion_status.png)

This chart represents the proportion of completed and pending tasks.

### Category-wise Completion Rate

![Category Analysis](charts/category_analysis.png)

This chart compares task completion percentages across different categories.

### Daily Task Completion Trend

![Completion Trend](charts/completion_trend.png)

This chart represents the number of tasks completed on different dates.

## 6. Testing and Exception Handling

| Test Case | Expected Result |
|---|---|
| Valid task creation | Task added |
| Task modification | Task updated |
| Task deletion | Task deleted |
| Task search | Matching records displayed |
| Empty task name | Input rejected |
| Invalid menu choice | Error displayed |
| Invalid task ID | Task not found |
| Invalid date | Input rejected |
| Invalid priority | Input rejected |
| Valid leap year date | Input accepted |
| Empty records | Handled safely |
| File access error | Exception handled |

Actual testing results and boundary input evidence are available in test_output.txt.

## 7. Demonstration Evidence

The application demonstration output is available in demo_output.txt.

Sample records are stored in tasks.csv. Generated charts are available in the charts folder.

## 8. Conclusion

TaskIntel successfully integrates task management, CSV file storage, productivity analysis, visualization and exception handling into a single Python application.

The system demonstrates the practical use of Python, Pandas and Matplotlib for task organization and productivity analysis.
