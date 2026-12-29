# SQLite employees

Written with AI assistance while following [Corey Schafer · Python SQLite Tutorial](https://www.youtube.com/watch?v=pd-0G0MigUA).

## Setup

Tested with Python 3.12. Run from the repository root.

## Run the exercise

Run `python employees.py`. Only the Python standard library is required.

The [in-memory exercise](https://www.youtube.com/watch?v=pd-0G0MigUA&t=1287s) creates a table, binds employee values to SQL parameters, and looks up both employees by last name. The [final sequence](https://www.youtube.com/watch?v=pd-0G0MigUA&t=1634s) changes Jane's pay and removes John.

```text
[('John', 'Doe', 80000), ('Jane', 'Doe', 90000)]
[('Jane', 'Doe', 95000)]
```

Each run starts empty. The example uses first and last names together to identify an employee.
