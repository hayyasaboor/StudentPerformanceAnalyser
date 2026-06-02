# Student Performance Analyzer

A Python CLI tool that ingests student score data from CSV files, computes descriptive statistics, and outputs a structured performance report — no external libraries required.

## Tech
- Python 3.x · stdlib only (`csv`, `os`)

## How to Run

```bash
python analyzer.py
```

Point it at your own data by changing `DATA_PATH` in `analyzer.py`, or drop a CSV into `sample_data/` with the same column structure.

## Expected CSV Format

```
student_id,name,math,science,english,history
S001,Ali Hassan,85,90,78,88
```

## Sample Output

```
============================================================
                 STUDENT PERFORMANCE REPORT
============================================================
ID      Name              Average   Band
------------------------------------------------------------
S008    Ayesha Baig       93.25     Excellent
S002    Sara Ahmed        91.5      Excellent
...

============================================================
                    SUBJECT STATISTICS
============================================================
Subject       Mean      Median    Variance
------------------------------------------------------------
Math          75.2      78.5      234.56
...

============================================================
                      CLASS SUMMARY
============================================================
Total Students  : 10
Class Average   : 77.3
Top Performer   : Ayesha Baig (93.25)
Needs Attention : Hamza Tariq (49.5)

Performance Distribution:
  Average                ██ (2)
  Excellent              ████ (4)
  Good                   ███ (3)
  Needs Improvement      █ (1)
```

## Project Structure

```
student-performance-analyzer/
├── analyzer.py       # Entry point — analysis + reporting
├── utils.py          # CSV loading, stats, classification helpers
└── sample_data/
    └── scores.csv    # Sample dataset (10 students, 4 subjects)
```
