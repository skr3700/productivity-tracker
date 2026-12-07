import os
import pandas as pd
import matplotlib.pyplot as plt

import storage

os.makedirs("charts", exist_ok=True)


def load_dataframe():
    tasks = storage.load_tasks()
    if not tasks:
        raise ValueError("No tasks found. Add some tasks first.")
    df = pd.DataFrame(tasks)
    df["due_date"] = pd.to_datetime(df["due_date"])
    df["completed_at"] = pd.to_datetime(df["completed_at"])
    return df


def summary(df):
    total = len(df)
    completed = (df["status"] == "Completed").sum()
    rate = completed / total * 100
    print("\n===== PRODUCTIVITY SUMMARY =====")
    print(f"Total tasks      : {total}")
    print(f"Completed        : {completed}")
    print(f"Pending          : {total - completed}")
    print(f"Completion rate  : {rate:.1f}%")
    print("\nTasks by category:")
    print(df["category"].value_counts().to_string())
    print("\nTasks by priority:")
    print(df["priority"].value_counts().to_string())
    print("\nCompletion rate by category (%):")
    print((df.groupby("category")["status"]
             .apply(lambda s: (s == "Completed").mean() * 100)
             .round(1).to_string()))

    pending = df[df["status"] == "Pending"]
    today = pd.Timestamp.today().normalize()
    overdue = pending[pending["due_date"] < today]
    print(f"\nOverdue pending tasks: {len(overdue)}")
    return rate


def chart_category(df):
    counts = df.groupby(["category", "status"]).size().unstack(fill_value=0)
    counts.plot(kind="bar", stacked=True, figsize=(7, 5))
    plt.title("Tasks by Category (Completed vs Pending)")
    plt.xlabel("Category")
    plt.ylabel("Number of Tasks")
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.savefig("charts/category_chart.png")
    plt.close()


def chart_priority(df):
    counts = df["priority"].value_counts()
    plt.figure(figsize=(6, 6))
    plt.pie(counts, labels=counts.index, autopct="%1.0f%%", startangle=90)
    plt.title("Task Distribution by Priority")
    plt.tight_layout()
    plt.savefig("charts/priority_chart.png")
    plt.close()


def chart_trend(df):
    done = df.dropna(subset=["completed_at"])
    if done.empty:
        print("No completed tasks yet, skipping trend chart.")
        return
    daily = done.groupby("completed_at").size()
    plt.figure(figsize=(8, 5))
    plt.plot(daily.index, daily.values, marker="o")
    plt.title("Tasks Completed Per Day")
    plt.xlabel("Date")
    plt.ylabel("Tasks Completed")
    plt.grid(True)
    plt.gcf().autofmt_xdate()
    plt.tight_layout()
    plt.savefig("charts/completion_trend.png")
    plt.close()


def insights(df, rate):
    print("\n===== INSIGHTS =====")
    pending = df[df["status"] == "Pending"]
    if not pending.empty:
        top = pending["category"].value_counts().idxmax()
        print(f"- '{top}' has the most pending tasks.")
    high_pending = len(pending[pending["priority"] == "High"])
    print(f"- {high_pending} high-priority task(s) are still pending.")
    if rate >= 70:
        print("- Great job! Your completion rate is strong.")
    elif rate >= 40:
        print("- Decent progress, focus on pending high-priority tasks.")
    else:
        print("- Low completion rate, try finishing small tasks first.")


def main():
    try:
        df = load_dataframe()
    except ValueError as e:
        print(f"Error: {e}")
        return
    rate = summary(df)
    chart_category(df)
    chart_priority(df)
    chart_trend(df)
    insights(df, rate)
    print("\nCharts saved in the 'charts' folder.")


if __name__ == "__main__":
    main()