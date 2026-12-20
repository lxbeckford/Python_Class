# -*- coding: utf-8 -*-
"""
Created on Sun Dec 14 11:42:05 2025

@author: User
"""

# -- coding: utf-8 --
import tkinter as tk
from tkinter import messagebox
import matplotlib.pyplot as plt

# -------------------------
# Data + helper functions
# -------------------------

SUBJECTS = ["Codelingual"]  # list (datatype)

def safe_int(text: str) -> int:
    """Convert input string to int (0..100) or raise ValueError."""
    value = int(text)
    if not (0 <= value <= 100):
        raise ValueError("Score must be 0..100")
    return value

def collect_scores(entries: dict) -> dict:
    """
    Read scores from entry widgets.
    Returns:
        scores = {
          "Liam": {"Codelingual": 90},
          ...
        }
    """
    scores = {}  # dict (datatype)
    for student_name, subj_entries in entries.items():
        scores[student_name] = {}
        for subject, entry in subj_entries.items():
            scores[student_name][subject] = safe_int(entry.get())
    return scores

def show_donut_plots(scores: dict) -> None:
    """Plot one donut chart per student."""
    students = list(scores.keys())

    fig, axes = plt.subplots(1, 3, figsize=(10, 4))
    fig.suptitle("Donut Charts: Scores by Subject", fontsize=14)

    for ax, student in zip(axes, students):
        values = [scores[student][s] for s in SUBJECTS]
        wedges, _ = ax.pie(values, labels=SUBJECTS, startangle=90)
        # donut hole
        centre_circle = plt.Circle((0, 0), 0.55, fc="white")
        ax.add_artist(centre_circle)
        ax.set_title(student)
        ax.axis("equal")

    plt.tight_layout()
    plt.show()

# -------------------------
# GUI
# -------------------------

def on_plot():
    """Button callback: read data, validate, plot donuts."""
    try:
        scores = collect_scores(entry_map)
        show_donut_plots(scores)
    except ValueError as e:
        messagebox.showerror("Invalid Input", str(e))

root = tk.Tk()
root.title("3 Students Score Donut Plot")

tk.Label(root, text="Enter scores (0 to 100) for each student:", font=("Arial", 11, "bold")).grid(
    row=0, column=0, columnspan=4, padx=8, pady=8, sticky="w"
)

# entry_map is a nested dict: {student: {subject: Entry}}
entry_map = {}

students = ["Liam   ", "Arnav", "Aarush"]

# Header row
tk.Label(root, text="Student").grid(row=1, column=0, padx=6, pady=4)
for j, subject in enumerate(SUBJECTS, start=1):
    tk.Label(root, text=subject).grid(row=1, column=j, padx=6, pady=4)

# Input rows
for i, student in enumerate(students, start=2):
    tk.Label(root, text=student).grid(row=i, column=0, padx=6, pady=4, sticky="w")
    entry_map[student] = {}
    for j, subject in enumerate(SUBJECTS, start=1):
        e = tk.Entry(root, width=8)
        e.insert(0, "0")  # default value
        e.grid(row=i, column=j, padx=6, pady=4)
        entry_map[student][subject] = e

# Button
tk.Button(root, text="Plot Donut Charts", command=on_plot, width=20).grid(
    row=6, column=0, columnspan=4, padx=8, pady=10
)

root.mainloop()