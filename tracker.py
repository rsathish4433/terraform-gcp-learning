#!/usr/bin/env python3
"""
Terraform GCP Learning Progress Tracker
Tracks daily exercises, GCP resources, and learning progress
"""

import json
import sqlite3
import sys
from datetime import datetime
from pathlib import Path
from typing import Optional
import argparse


class LearningTracker:
    def __init__(self, db_path: str = "learning_progress.db"):
        self.db_path = db_path
        self.init_database()

    def init_database(self):
        """Initialize SQLite database with required tables"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Daily Progress Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS daily_progress (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                day_number INTEGER NOT NULL,
                date TEXT NOT NULL,
                topic TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'pending',
                time_spent_minutes INTEGER DEFAULT 0,
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # GCP Resources Created Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS gcp_resources (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                day_number INTEGER NOT NULL,
                date TEXT NOT NULL,
                resource_type TEXT NOT NULL,
                resource_name TEXT NOT NULL,
                resource_id TEXT,
                status TEXT NOT NULL DEFAULT 'active',
                project_id TEXT,
                notes TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Exercises Completed Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS exercises (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                day_number INTEGER NOT NULL,
                date TEXT NOT NULL,
                exercise_name TEXT NOT NULL,
                status TEXT NOT NULL DEFAULT 'pending',
                code_link TEXT,
                git_commit TEXT,
                issues_faced TEXT,
                resolution TEXT,
                time_to_complete_minutes INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # Learning Notes Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS learning_notes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                day_number INTEGER NOT NULL,
                date TEXT NOT NULL,
                topic TEXT NOT NULL,
                note TEXT NOT NULL,
                category TEXT,
                importance TEXT DEFAULT 'medium',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # GitHub Commits Table
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS github_commits (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                day_number INTEGER NOT NULL,
                date TEXT NOT NULL,
                commit_hash TEXT NOT NULL,
                commit_message TEXT NOT NULL,
                file_changes INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        conn.commit()
        conn.close()

    def log_daily_progress(
        self,
        day_number: int,
        topic: str,
        status: str = "in_progress",
        time_spent: int = 0,
        notes: str = "",
    ):
        """Log daily progress"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        today = datetime.now().strftime("%Y-%m-%d")

        cursor.execute(
            """
            INSERT INTO daily_progress
            (day_number, date, topic, status, time_spent_minutes, notes)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (day_number, today, topic, status, time_spent, notes),
        )

        conn.commit()
        conn.close()
        print(f"✅ Logged Day {day_number}: {topic} - Status: {status}")

    def log_gcp_resource(
        self,
        day_number: int,
        resource_type: str,
        resource_name: str,
        resource_id: str = "",
        project_id: str = "",
        notes: str = "",
    ):
        """Log GCP resource creation"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        today = datetime.now().strftime("%Y-%m-%d")

        cursor.execute(
            """
            INSERT INTO gcp_resources
            (day_number, date, resource_type, resource_name, resource_id, project_id, notes, status)
            VALUES (?, ?, ?, ?, ?, ?, ?, 'active')
            """,
            (day_number, today, resource_type, resource_name, resource_id, project_id, notes),
        )

        conn.commit()
        conn.close()
        print(f"✅ Logged GCP Resource: {resource_type} - {resource_name}")

    def log_exercise(
        self,
        day_number: int,
        exercise_name: str,
        status: str = "in_progress",
        code_link: str = "",
        git_commit: str = "",
        issues_faced: str = "",
        time_to_complete: int = 0,
    ):
        """Log exercise completion"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        today = datetime.now().strftime("%Y-%m-%d")

        cursor.execute(
            """
            INSERT INTO exercises
            (day_number, date, exercise_name, status, code_link, git_commit, issues_faced, time_to_complete_minutes)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (day_number, today, exercise_name, status, code_link, git_commit, issues_faced, time_to_complete),
        )

        conn.commit()
        conn.close()
        print(f"✅ Logged Exercise: {exercise_name} - Status: {status}")

    def log_note(
        self,
        day_number: int,
        topic: str,
        note: str,
        category: str = "general",
        importance: str = "medium",
    ):
        """Log learning note"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        today = datetime.now().strftime("%Y-%m-%d")

        cursor.execute(
            """
            INSERT INTO learning_notes
            (day_number, date, topic, note, category, importance)
            VALUES (?, ?, ?, ?, ?, ?)
            """,
            (day_number, today, topic, note, category, importance),
        )

        conn.commit()
        conn.close()
        print(f"📝 Logged Note: {topic} ({importance})")

    def log_commit(
        self,
        day_number: int,
        commit_hash: str,
        commit_message: str,
        file_changes: int = 0,
    ):
        """Log GitHub commit"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        today = datetime.now().strftime("%Y-%m-%d")

        cursor.execute(
            """
            INSERT INTO github_commits
            (day_number, date, commit_hash, commit_message, file_changes)
            VALUES (?, ?, ?, ?, ?)
            """,
            (day_number, today, commit_hash, commit_message, file_changes),
        )

        conn.commit()
        conn.close()
        print(f"🔗 Logged Commit: {commit_hash[:7]} - {commit_message}")

    def get_progress_summary(self) -> dict:
        """Get overall progress summary"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Total days logged
        cursor.execute("SELECT COUNT(DISTINCT day_number) FROM daily_progress")
        total_days = cursor.fetchone()[0]

        # Completed exercises
        cursor.execute("SELECT COUNT(*) FROM exercises WHERE status = 'completed'")
        completed_exercises = cursor.fetchone()[0]

        # Total exercises
        cursor.execute("SELECT COUNT(*) FROM exercises")
        total_exercises = cursor.fetchone()[0]

        # Total time spent
        cursor.execute("SELECT SUM(time_spent_minutes) FROM daily_progress")
        total_time = cursor.fetchone()[0] or 0

        # Total GCP resources created
        cursor.execute("SELECT COUNT(*) FROM gcp_resources")
        total_resources = cursor.fetchone()[0]

        # Total commits
        cursor.execute("SELECT COUNT(*) FROM github_commits")
        total_commits = cursor.fetchone()[0]

        conn.close()

        return {
            "total_days_logged": total_days,
            "completed_exercises": completed_exercises,
            "total_exercises": total_exercises,
            "completion_percentage": (
                (completed_exercises / total_exercises * 100) if total_exercises > 0 else 0
            ),
            "total_time_spent_hours": total_time / 60,
            "total_gcp_resources": total_resources,
            "total_commits": total_commits,
        }

    def get_day_details(self, day_number: int) -> dict:
        """Get details for a specific day"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Get daily progress
        cursor.execute("SELECT * FROM daily_progress WHERE day_number = ? ORDER BY created_at DESC", (day_number,))
        progress = cursor.fetchone()

        # Get exercises for the day
        cursor.execute("SELECT * FROM exercises WHERE day_number = ?", (day_number,))
        exercises = cursor.fetchall()

        # Get GCP resources for the day
        cursor.execute("SELECT * FROM gcp_resources WHERE day_number = ?", (day_number,))
        resources = cursor.fetchall()

        # Get notes for the day
        cursor.execute("SELECT * FROM learning_notes WHERE day_number = ?", (day_number,))
        notes = cursor.fetchall()

        # Get commits for the day
        cursor.execute("SELECT * FROM github_commits WHERE day_number = ?", (day_number,))
        commits = cursor.fetchall()

        conn.close()

        return {
            "day_number": day_number,
            "progress": progress,
            "exercises": exercises,
            "resources": resources,
            "notes": notes,
            "commits": commits,
        }

    def display_progress_report(self):
        """Display formatted progress report"""
        summary = self.get_progress_summary()

        print("\n" + "=" * 60)
        print("📊 TERRAFORM GCP LEARNING PROGRESS REPORT")
        print("=" * 60)
        print(f"Days Logged:              {summary['total_days_logged']}")
        print(f"Exercises Completed:      {summary['completed_exercises']}/{summary['total_exercises']}")
        print(f"Completion Rate:          {summary['completion_percentage']:.1f}%")
        print(f"Total Time Invested:      {summary['total_time_spent_hours']:.1f} hours")
        print(f"GCP Resources Created:    {summary['total_gcp_resources']}")
        print(f"GitHub Commits:           {summary['total_commits']}")
        print("=" * 60 + "\n")

    def display_day_report(self, day_number: int):
        """Display formatted report for a specific day"""
        details = self.get_day_details(day_number)

        print(f"\n" + "=" * 60)
        print(f"📅 DAY {day_number} DETAILS")
        print("=" * 60)

        if details["progress"]:
            p = details["progress"]
            print(f"\n📌 Daily Progress:")
            print(f"   Topic: {p[2]}")
            print(f"   Status: {p[3]}")
            print(f"   Time Spent: {p[4]} minutes")
            if p[5]:
                print(f"   Notes: {p[5]}")

        if details["exercises"]:
            print(f"\n✍️  Exercises ({len(details['exercises'])}):")
            for ex in details["exercises"]:
                print(f"   - {ex[3]} ({ex[4]})")
                if ex[6]:
                    print(f"     Code: {ex[6]}")

        if details["resources"]:
            print(f"\n☁️  GCP Resources ({len(details['resources'])}):")
            for res in details["resources"]:
                print(f"   - {res[2]}: {res[3]} ({res[8]})")

        if details["notes"]:
            print(f"\n📝 Learning Notes ({len(details['notes'])}):")
            for note in details["notes"]:
                print(f"   - [{note[6]}] {note[3]}: {note[4][:50]}...")

        if details["commits"]:
            print(f"\n🔗 GitHub Commits ({len(details['commits'])}):")
            for commit in details["commits"]:
                print(f"   - {commit[3][:7]}: {commit[4]}")

        print("=" * 60 + "\n")


def main():
    parser = argparse.ArgumentParser(description="Terraform GCP Learning Tracker")
    subparsers = parser.add_subparsers(dest="command", help="Commands")

    # Log daily progress
    daily_parser = subparsers.add_parser("daily", help="Log daily progress")
    daily_parser.add_argument("--day", type=int, required=True, help="Day number")
    daily_parser.add_argument("--topic", required=True, help="Topic covered")
    daily_parser.add_argument("--status", default="in_progress", help="Status (pending/in_progress/completed)")
    daily_parser.add_argument("--time", type=int, default=0, help="Time spent in minutes")
    daily_parser.add_argument("--notes", default="", help="Additional notes")

    # Log GCP resource
    resource_parser = subparsers.add_parser("resource", help="Log GCP resource")
    resource_parser.add_argument("--day", type=int, required=True, help="Day number")
    resource_parser.add_argument("--type", required=True, help="Resource type (e.g., compute_instance, vpc)")
    resource_parser.add_argument("--name", required=True, help="Resource name")
    resource_parser.add_argument("--id", default="", help="Resource ID")
    resource_parser.add_argument("--project", default="", help="GCP Project ID")
    resource_parser.add_argument("--notes", default="", help="Notes")

    # Log exercise
    exercise_parser = subparsers.add_parser("exercise", help="Log exercise")
    exercise_parser.add_argument("--day", type=int, required=True, help="Day number")
    exercise_parser.add_argument("--name", required=True, help="Exercise name")
    exercise_parser.add_argument("--status", default="in_progress", help="Status")
    exercise_parser.add_argument("--code", default="", help="Code link/path")
    exercise_parser.add_argument("--commit", default="", help="Git commit hash")
    exercise_parser.add_argument("--issues", default="", help="Issues faced")
    exercise_parser.add_argument("--time", type=int, default=0, help="Time to complete")

    # Log note
    note_parser = subparsers.add_parser("note", help="Log learning note")
    note_parser.add_argument("--day", type=int, required=True, help="Day number")
    note_parser.add_argument("--topic", required=True, help="Topic")
    note_parser.add_argument("--text", required=True, help="Note text")
    note_parser.add_argument("--category", default="general", help="Category")
    note_parser.add_argument("--importance", default="medium", help="Importance (low/medium/high)")

    # Log commit
    commit_parser = subparsers.add_parser("commit", help="Log GitHub commit")
    commit_parser.add_argument("--day", type=int, required=True, help="Day number")
    commit_parser.add_argument("--hash", required=True, help="Commit hash")
    commit_parser.add_argument("--message", required=True, help="Commit message")
    commit_parser.add_argument("--files", type=int, default=0, help="Number of files changed")

    # View progress
    subparsers.add_parser("progress", help="Show overall progress")

    # View day details
    day_parser = subparsers.add_parser("day", help="Show day details")
    day_parser.add_argument("--number", type=int, required=True, help="Day number")

    args = parser.parse_args()
    tracker = LearningTracker()

    if args.command == "daily":
        tracker.log_daily_progress(
            args.day,
            args.topic,
            args.status,
            args.time,
            args.notes,
        )

    elif args.command == "resource":
        tracker.log_gcp_resource(
            args.day,
            args.type,
            args.name,
            args.id,
            args.project,
            args.notes,
        )

    elif args.command == "exercise":
        tracker.log_exercise(
            args.day,
            args.name,
            args.status,
            args.code,
            args.commit,
            args.issues,
            args.time,
        )

    elif args.command == "note":
        tracker.log_note(
            args.day,
            args.topic,
            args.text,
            args.category,
            args.importance,
        )

    elif args.command == "commit":
        tracker.log_commit(
            args.day,
            args.hash,
            args.message,
            args.files,
        )

    elif args.command == "progress":
        tracker.display_progress_report()

    elif args.command == "day":
        tracker.display_day_report(args.number)

    else:
        parser.print_help()


if __name__ == "__main__":
    main()
