"""
Student Performance Analyzer
Reads student scores from CSV, computes per-student and per-subject
statistics, and prints a structured performance report.
"""

from utils import load_csv, get_subject_columns, compute_stats, classify_performance

DATA_PATH = "sample_data/scores.csv"


def analyze_students(records, subjects):
    """Compute each student's average and performance band."""
    results = []
    for record in records:
        scores = [float(record[s]) for s in subjects]
        average = round(sum(scores) / len(scores), 2)
        results.append({
            "id": record["student_id"],
            "name": record["name"],
            "average": average,
            "band": classify_performance(average),
            "scores": dict(zip(subjects, scores)),
        })
    return results


def analyze_subjects(records, subjects):
    """Compute mean, median, and variance for each subject."""
    stats = {}
    for subject in subjects:
        values = [float(r[subject]) for r in records]
        mean, median, variance = compute_stats(values)
        stats[subject] = {"mean": mean, "median": median, "variance": variance}
    return stats


def print_student_report(student_results):
    print("\n" + "=" * 60)
    print(f"{'STUDENT PERFORMANCE REPORT':^60}")
    print("=" * 60)
    header = f"{'ID':<8}{'Name':<18}{'Average':<10}{'Band'}"
    print(header)
    print("-" * 60)
    for s in sorted(student_results, key=lambda x: x["average"], reverse=True):
        print(f"{s['id']:<8}{s['name']:<18}{s['average']:<10}{s['band']}")


def print_subject_report(subject_stats):
    print("\n" + "=" * 60)
    print(f"{'SUBJECT STATISTICS':^60}")
    print("=" * 60)
    header = f"{'Subject':<14}{'Mean':<10}{'Median':<10}{'Variance'}"
    print(header)
    print("-" * 60)
    for subject, stats in subject_stats.items():
        print(f"{subject.capitalize():<14}{stats['mean']:<10}{stats['median']:<10}{stats['variance']}")


def print_class_summary(student_results):
    bands = {}
    for s in student_results:
        bands[s["band"]] = bands.get(s["band"], 0) + 1
    total = len(student_results)
    averages = [s["average"] for s in student_results]
    class_mean, _, _ = compute_stats(averages)
    top = max(student_results, key=lambda x: x["average"])
    bottom = min(student_results, key=lambda x: x["average"])

    print("\n" + "=" * 60)
    print(f"{'CLASS SUMMARY':^60}")
    print("=" * 60)
    print(f"Total Students  : {total}")
    print(f"Class Average   : {class_mean}")
    print(f"Top Performer   : {top['name']} ({top['average']})")
    print(f"Needs Attention : {bottom['name']} ({bottom['average']})")
    print("\nPerformance Distribution:")
    for band, count in sorted(bands.items()):
        bar = "█" * count
        print(f"  {band:<22} {bar} ({count})")


def main():
    records = load_csv(DATA_PATH)
    subjects = get_subject_columns(records[0])

    student_results = analyze_students(records, subjects)
    subject_stats = analyze_subjects(records, subjects)

    print_student_report(student_results)
    print_subject_report(subject_stats)
    print_class_summary(student_results)
    print()


if __name__ == "__main__":
    main()
