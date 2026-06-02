import csv
import os


def load_csv(filepath):
    """Load student data from a CSV file. Returns list of dicts."""
    if not os.path.exists(filepath):
        raise FileNotFoundError(f"Data file not found: {filepath}")
    with open(filepath, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def get_subject_columns(row):
    """Return subject column names by excluding metadata fields."""
    excluded = {"student_id", "name"}
    return [k for k in row.keys() if k not in excluded]


def compute_stats(values):
    """Return mean, median, and variance for a list of numbers."""
    n = len(values)
    if n == 0:
        return None, None, None
    mean = sum(values) / n
    sorted_vals = sorted(values)
    mid = n // 2
    median = sorted_vals[mid] if n % 2 != 0 else (sorted_vals[mid - 1] + sorted_vals[mid]) / 2
    variance = sum((x - mean) ** 2 for x in values) / n
    return round(mean, 2), round(median, 2), round(variance, 2)


def classify_performance(average):
    """Map a numeric average to a performance band."""
    if average >= 85:
        return "Excellent"
    elif average >= 70:
        return "Good"
    elif average >= 55:
        return "Average"
    else:
        return "Needs Improvement"
