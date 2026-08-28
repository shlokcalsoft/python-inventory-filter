# Python Inventory Filter

A Python Object-Oriented Programming application that reads inventory information from a JSON file and filters the inventory based on Memory, CPU, or Operating System type.

## Problem Statement

Given a JSON file containing inventory information, filter the JSON data based on the following criteria:

* **Memory** — Display the inventory element with maximum memory.
* **CPU** — Display the inventory element with maximum CPU.
* **Linux** — Display all inventory elements matching Linux.
* **Windows** — Display all inventory elements matching Windows.

The program also raises appropriate exceptions when the filter criteria is missing or invalid.

## Features

* Object-Oriented Python design
* JSON file processing
* Maximum Memory filtering
* Maximum CPU filtering
* Linux OS filtering
* Windows OS filtering
* Custom exception handling
* Command-line arguments
* Efficient single-pass search for maximum values
* No external Python dependencies

## Project Structure

```text
python-inventory-filter/
│
├── inventory_filter/
│   ├── __init__.py
│   ├── inventory.py
│   └── exceptions.py
│
├── data/
│   └── inventory.json
│
├── screenshots/
│   ├── max-memory.png
│   ├── os-filtering1.png
│   ├── os-filtering2.png
│   └── exception-handling.png
│
├── main.py
├── requirements.txt
├── .gitignore
└── README.md
```

## Requirements

* Python 3.8 or higher
* No external packages are required.

The application uses Python standard-library modules such as:

* `json`
* `re`
* `argparse`

## How to Run

Open a terminal in the project directory:

```bash
python main.py <filter_criteria>
```

The supported filter criteria are:

```text
memory
cpu
linux
windows
```

## Filtering Options

### 1. Maximum Memory

Run:

```bash
python main.py memory
```

This finds the inventory element with the maximum memory.

Sample result:

```text
Filter Criteria: memory
--------------------------------------------------
{
    "ip": "10.217.09.24",
    "os": "Linux",
    "memory": "16GB",
    "cpu": "1Ghz",
    "disk": "100GB"
}
```

### 2. Maximum CPU

Run:

```bash
python main.py cpu
```

This finds the inventory element with the maximum CPU value.

Sample result:

```text
Filter Criteria: cpu
--------------------------------------------------
{
    "ip": "10.217.09.19",
    "os": "Windows",
    "memory": "4GB",
    "cpu": "3.8Ghz",
    "disk": "150GB"
}
```

### 3. Windows Hosts

Run:

```bash
python main.py windows
```

This displays all inventory elements whose operating system is Windows.

### 4. Linux Hosts

Run:

```bash
python main.py linux
```

This displays all inventory elements whose operating system is Linux.

The Linux filter operates on the OS information stored in the JSON inventory. A Linux server is not required to execute this filter.

## Exception Handling

The application handles the following cases.

### Missing Filter Criteria

If no filter criteria is provided:

```bash
python main.py
```

The application raises and handles a custom `MissingFilterCriteriaError`.

Example:

```text
ERROR: Filter criteria is required. Use memory, cpu, linux, or windows.
```

### Invalid Filter Criteria

If an unsupported filter is provided:

```bash
python main.py invalid
```

The application raises and handles a custom `InvalidFilterCriteriaError`.

Example:

```text
ERROR: Invalid filter criteria: 'invalid'. Valid criteria are: memory, cpu, linux, windows.
```

## Object-Oriented Design

The application uses the `InventoryFilter` class to encapsulate the inventory filtering functionality.

### `InventoryFilter`

Responsible for:

* Loading the JSON inventory
* Extracting numeric values from Memory and CPU fields
* Finding maximum Memory
* Finding maximum CPU
* Filtering inventory by Operating System

### Custom Exceptions

The `exceptions.py` module contains:

* `InventoryFilterError`
* `MissingFilterCriteriaError`
* `InvalidFilterCriteriaError`

This separates exception handling from the main business logic.

## Optimization

The maximum Memory and CPU values are found using a **single-pass approach**.

Instead of sorting the complete inventory, the application keeps track of the current maximum while iterating through the records.

For maximum Memory and CPU:

```text
Time Complexity: O(n)
Space Complexity: O(1)
```

For OS filtering:

```text
Time Complexity: O(n)
Space Complexity: O(k)
```

Where:

* `n` = total number of inventory records
* `k` = number of records matching the requested OS

This approach avoids unnecessary sorting and additional copies of the inventory data.

## Custom Input File

A different JSON file can be supplied using the `--file` option.

Example:

```bash
python main.py memory --file data/inventory.json
```

## Sample Test Commands

```bash
python main.py memory
python main.py cpu
python main.py windows
python main.py linux
python main.py
python main.py invalid
```

## Screenshots

The `screenshots` directory contains screenshots demonstrating:

* Maximum Memory filtering
* Windows and Linux OS filtering
* Missing and invalid filter criteria exception handling

## Technologies Used

* Python
* Object-Oriented Programming
* JSON
* Regular Expressions
* Command-Line Arguments
* Custom Exception Handling

## Author

**Shlok Biyani**
