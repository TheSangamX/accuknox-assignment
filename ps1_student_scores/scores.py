from pathlib import Path

import matplotlib.pyplot as plt
import requests

URL = "http://127.0.0.1:8000/scores"
CHART_FILE = Path(__file__).parent / "chart.png"

def fetch_scores():
    r = requests.get(URL, timeout=10)
    r.raise_for_status()
    return r.json()

def average_score(students):
    if not students:
        return None
    return sum(s["score"] for s in students) / len(students)

def draw_chart(students, average):
    names = [s["name"] for s in students]
    scores = [s["score"] for s in students]

    plt.bar(names, scores)
    plt.axhline(average, color="red", linestyle="--", label=f"Average: {average:.2f}")
    plt.title("Student scores")
    plt.xlabel("Student")
    plt.ylabel("Score")
    plt.ylim(0, 100)
    plt.legend()
    plt.savefig(CHART_FILE)
    plt.close()

def main():
    try:
        students = fetch_scores()
    except requests.RequestException as e:
        print("Could not fetch scores from the API:", e)
        return

    average = average_score(students)
    if average is None:
        print("No student scores found.")
        return

    print(f"Average score: {average:.2f}")
    draw_chart(students, average)
    print("Chart saved to", CHART_FILE)

if __name__ == "__main__":
    main()