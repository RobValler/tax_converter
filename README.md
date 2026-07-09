# Trading212 Steuerreport v0.1

A Python tool to analyse a Trading 212 CSV export
as the foundation for a German tax report.

## Requirements

Python 3.10+

No external packages required.

## Installation

Copy your Trading 212 export into:

input/Trading212_2025.csv


## Run

Open a terminal in this folder:

python main.py


## Output

The program creates:

output/steuerreport_2025.log


## Current features

- CSV import
- Transaction classification
- Basic validation
- Logging


## Planned features

v0.2
- FIFO calculation

v0.3
- German tax summary

v0.4
- PDF and Excel Steuerberater report
