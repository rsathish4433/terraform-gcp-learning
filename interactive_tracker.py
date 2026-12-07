#!/usr/bin/env python3
"""
Interactive Daily Tracker - Quick setup for each day
Provides a simple interactive interface for logging daily activities
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

from tracker import LearningTracker
import json
from datetime import datetime


class InteractiveTracker:
    def __init__(self):
        self.tracker = LearningTracker()

    def display_menu(self):
        print("\n" + "=" * 50)
        print("🎓 TERRAFORM GCP LEARNING - INTERACTIVE TRACKER")
        print("=" * 50)
        print("\nWhat would you like to log?")
        print("1. Daily Progress")
        print("2. GCP Resource Created")
        print("3. Exercise Completed")
        print("4. Learning Note")
        print("5. GitHub Commit")
        print("6. View Progress Report")
        print("7. View Day Details")
        print("8. Exit")
        print("-" * 50)

    def get_input(self, prompt, input_type=str, required=True):
        """Get validated input from user"""
        while True:
            try:
                value = input(prompt).strip()
                if required and not value:
                    print("⚠️  This field is required!")
                    continue
                if input_type == int:
                    return int(value)
                return value
            except ValueError:
                print(f"⚠️  Please enter a valid {input_type.__name__}")
            except KeyboardInterrupt:
                print("\n❌ Cancelled")
                return None

    def get_yes_no(self, prompt):
        """Get yes/no input from user"""
        while True:
            response = input(f"{prompt} (y/n): ").strip().lower()
            if response in ["y", "yes"]:
                return True
            elif response in ["n", "no"]:
                return False
            print("⚠️  Please enter y or n")

    def log_daily_progress_interactive(self):
        """Interactive daily progress logging"""
        print("\n📌 LOG DAILY PROGRESS")
        print("-" * 50)

        day_number = self.get_input("Day number: ", int)
        if day_number is None:
            return

        topic = self.get_input("Topic covered: ")
        if topic is None:
            return

        print("Status options: pending, in_progress, completed")
        status = self.get_input("Status [in_progress]: ", required=False) or "in_progress"

        time_spent = self.get_input("Time spent (minutes) [0]: ", int, required=False) or 0

        notes = self.get_input("Notes (optional): ", required=False)

        # Confirm before saving
        print("\n📋 Review before saving:")
        print(f"  Day: {day_number}")
        print(f"  Topic: {topic}")
        print(f"  Status: {status}")
        print(f"  Time: {time_spent} minutes")
        if notes:
            print(f"  Notes: {notes}")

        if self.get_yes_no("\nSave this entry?"):
            self.tracker.log_daily_progress(day_number, topic, status, time_spent, notes)

    def log_resource_interactive(self):
        """Interactive GCP resource logging"""
        print("\n☁️  LOG GCP RESOURCE")
        print("-" * 50)

        day_number = self.get_input("Day number: ", int)
        if day_number is None:
            return

        print("Common types: compute_instance, vpc, subnet, firewall_rule, cloud_sql, cloud_run, gke_cluster, cloud_storage, etc.")
        resource_type = self.get_input("Resource type: ")
        if resource_type is None:
            return

        resource_name = self.get_input("Resource name: ")
        if resource_name is None:
            return

        resource_id = self.get_input("Resource ID (optional): ", required=False)
        project_id = self.get_input("GCP Project ID (optional): ", required=False)
        notes = self.get_input("Notes (optional): ", required=False)

        # Confirm before saving
        print("\n📋 Review before saving:")
        print(f"  Day: {day_number}")
        print(f"  Type: {resource_type}")
        print(f"  Name: {resource_name}")
        if resource_id:
            print(f"  ID: {resource_id}")
        if project_id:
            print(f"  Project: {project_id}")
        if notes:
            print(f"  Notes: {notes}")

        if self.get_yes_no("\nSave this resource?"):
            self.tracker.log_gcp_resource(day_number, resource_type, resource_name, resource_id, project_id, notes)

    def log_exercise_interactive(self):
        """Interactive exercise logging"""
        print("\n✍️  LOG EXERCISE")
        print("-" * 50)

        day_number = self.get_input("Day number: ", int)
        if day_number is None:
            return

        exercise_name = self.get_input("Exercise name: ")
        if exercise_name is None:
            return

        print("Status options: pending, in_progress, completed, blocked")
        status = self.get_input("Status [completed]: ", required=False) or "completed"

        code_link = self.get_input("Code file/link (optional): ", required=False)
        git_commit = self.get_input("Git commit hash (optional): ", required=False)

        time_to_complete = self.get_input("Time to complete (minutes) [0]: ", int, required=False) or 0

        issues_faced = self.get_input("Issues faced (optional): ", required=False)

        # Confirm before saving
        print("\n📋 Review before saving:")
        print(f"  Day: {day_number}")
        print(f"  Exercise: {exercise_name}")
        print(f"  Status: {status}")
        print(f"  Time: {time_to_complete} minutes")
        if code_link:
            print(f"  Code: {code_link}")
        if git_commit:
            print(f"  Commit: {git_commit}")
        if issues_faced:
            print(f"  Issues: {issues_faced}")

        if self.get_yes_no("\nSave this exercise?"):
            self.tracker.log_exercise(
                day_number,
                exercise_name,
                status,
                code_link,
                git_commit,
                issues_faced,
                time_to_complete,
            )

    def log_note_interactive(self):
        """Interactive note logging"""
        print("\n📝 LOG LEARNING NOTE")
        print("-" * 50)

        day_number = self.get_input("Day number: ", int)
        if day_number is None:
            return

        topic = self.get_input("Topic: ")
        if topic is None:
            return

        note = self.get_input("Note content: ")
        if note is None:
            return

        print("Categories: general, concept, troubleshooting, tip, best_practice, etc.")
        category = self.get_input("Category [general]: ", required=False) or "general"

        print("Importance: low, medium, high")
        importance = self.get_input("Importance [medium]: ", required=False) or "medium"

        # Confirm before saving
        print("\n📋 Review before saving:")
        print(f"  Day: {day_number}")
        print(f"  Topic: {topic}")
        print(f"  Category: {category}")
        print(f"  Importance: {importance}")
        print(f"  Note: {note}")

        if self.get_yes_no("\nSave this note?"):
            self.tracker.log_note(day_number, topic, note, category, importance)

    def log_commit_interactive(self):
        """Interactive commit logging"""
        print("\n🔗 LOG GITHUB COMMIT")
        print("-" * 50)

        day_number = self.get_input("Day number: ", int)
        if day_number is None:
            return

        commit_hash = self.get_input("Commit hash (or first 7 chars): ")
        if commit_hash is None:
            return

        commit_message = self.get_input("Commit message: ")
        if commit_message is None:
            return

        file_changes = self.get_input("Files changed [0]: ", int, required=False) or 0

        # Confirm before saving
        print("\n📋 Review before saving:")
        print(f"  Day: {day_number}")
        print(f"  Hash: {commit_hash}")
        print(f"  Message: {commit_message}")
        print(f"  Files: {file_changes}")

        if self.get_yes_no("\nSave this commit?"):
            self.tracker.log_commit(day_number, commit_hash, commit_message, file_changes)

    def view_progress(self):
        """View progress report"""
        self.tracker.display_progress_report()
        input("Press Enter to continue...")

    def view_day_details(self):
        """View details for a specific day"""
        day_number = self.get_input("Day number: ", int)
        if day_number is not None:
            self.tracker.display_day_report(day_number)
            input("Press Enter to continue...")

    def run(self):
        """Main interactive loop"""
        try:
            while True:
                self.display_menu()
                choice = input("Choose an option (1-8): ").strip()

                if choice == "1":
                    self.log_daily_progress_interactive()
                elif choice == "2":
                    self.log_resource_interactive()
                elif choice == "3":
                    self.log_exercise_interactive()
                elif choice == "4":
                    self.log_note_interactive()
                elif choice == "5":
                    self.log_commit_interactive()
                elif choice == "6":
                    self.view_progress()
                elif choice == "7":
                    self.view_day_details()
                elif choice == "8":
                    print("\n✅ Thank you for learning! Keep up the great work! 🚀\n")
                    break
                else:
                    print("⚠️  Invalid option. Please choose 1-8")

        except KeyboardInterrupt:
            print("\n\n✅ Tracker closed. See you tomorrow! 🚀\n")


if __name__ == "__main__":
    tracker = InteractiveTracker()
    tracker.run()
