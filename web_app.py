#!/usr/bin/env python3
"""Browser interface for the learning progress tracker."""

import os
import sqlite3
from pathlib import Path
from typing import Optional

from flask import Flask, flash, redirect, render_template, request, url_for

from tracker import LearningTracker


BASE_DIR = Path(__file__).resolve().parent


def positive_int(value: str, field: str, default: Optional[int] = None) -> int:
    if value == "" and default is not None:
        return default
    try:
        number = int(value)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"{field} must be a number.") from exc
    if number < 0:
        raise ValueError(f"{field} cannot be negative.")
    return number


def required(form, field: str, label: str) -> str:
    value = form.get(field, "").strip()
    if not value:
        raise ValueError(f"{label} is required.")
    return value


def create_app(test_config: Optional[dict] = None) -> Flask:
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("TRACKER_SECRET_KEY", "local-development-key"),
        DATABASE=os.environ.get(
            "TRACKER_DB_PATH", str(BASE_DIR / "learning_progress.db")
        ),
        APP_TITLE=os.environ.get("TRACKER_APP_TITLE", "Learning Journey Tracker"),
        APP_SUBTITLE=os.environ.get(
            "TRACKER_APP_SUBTITLE",
            "Capture progress, practice, resources, and discoveries in one place.",
        ),
    )
    if test_config:
        app.config.update(test_config)

    tracker = LearningTracker(app.config["DATABASE"])

    def recent_activities(limit: int = 12) -> list[sqlite3.Row]:
        with sqlite3.connect(tracker.db_path) as connection:
            connection.row_factory = sqlite3.Row
            return connection.execute(
                """
                SELECT 'Daily progress' AS type, day_number, topic AS name,
                       status, created_at
                FROM daily_progress
                UNION ALL
                SELECT 'Exercise', day_number, exercise_name, status, created_at
                FROM exercises
                UNION ALL
                SELECT 'Resource', day_number, resource_name, status, created_at
                FROM gcp_resources
                UNION ALL
                SELECT 'Note', day_number, topic, importance, created_at
                FROM learning_notes
                UNION ALL
                SELECT 'Commit', day_number, commit_message, 'logged', created_at
                FROM github_commits
                ORDER BY created_at DESC
                LIMIT ?
                """,
                (limit,),
            ).fetchall()

    @app.context_processor
    def app_settings():
        return {
            "app_title": app.config["APP_TITLE"],
            "app_subtitle": app.config["APP_SUBTITLE"],
        }

    @app.get("/")
    def index():
        summary = tracker.get_progress_summary()
        return render_template(
            "index.html",
            summary=summary,
            activities=recent_activities(),
        )

    @app.post("/entries")
    def add_entry():
        try:
            entry_type = required(request.form, "entry_type", "Entry type")
            day = positive_int(
                required(request.form, "day_number", "Day number"), "Day number"
            )
            if entry_type == "daily":
                tracker.log_daily_progress(
                    day,
                    required(request.form, "topic", "Topic"),
                    required(request.form, "status", "Status"),
                    positive_int(request.form.get("time_spent", "0"), "Time spent", 0),
                    request.form.get("notes", "").strip(),
                )
            elif entry_type == "exercise":
                tracker.log_exercise(
                    day,
                    required(request.form, "exercise_name", "Exercise name"),
                    required(request.form, "status", "Status"),
                    request.form.get("code_link", "").strip(),
                    request.form.get("git_commit", "").strip(),
                    request.form.get("issues_faced", "").strip(),
                    positive_int(
                        request.form.get("time_to_complete", "0"),
                        "Time to complete",
                        0,
                    ),
                )
            elif entry_type == "resource":
                tracker.log_gcp_resource(
                    day,
                    required(request.form, "resource_type", "Resource type"),
                    required(request.form, "resource_name", "Resource name"),
                    request.form.get("resource_id", "").strip(),
                    request.form.get("project_id", "").strip(),
                    request.form.get("notes", "").strip(),
                )
            elif entry_type == "note":
                tracker.log_note(
                    day,
                    required(request.form, "topic", "Topic"),
                    required(request.form, "note", "Note"),
                    request.form.get("category", "general").strip(),
                    required(request.form, "importance", "Importance"),
                )
            elif entry_type == "commit":
                tracker.log_commit(
                    day,
                    required(request.form, "commit_hash", "Commit hash"),
                    required(request.form, "commit_message", "Commit message"),
                    positive_int(
                        request.form.get("file_changes", "0"), "File changes", 0
                    ),
                )
            else:
                raise ValueError("Unknown entry type.")
        except (ValueError, sqlite3.Error) as exc:
            flash(str(exc), "error")
        else:
            flash(f"{entry_type.replace('_', ' ').title()} entry saved.", "success")

        return redirect(url_for("index"))

    return app


app = create_app()


if __name__ == "__main__":
    app.run(
        host=os.environ.get("TRACKER_HOST", "127.0.0.1"),
        port=int(os.environ.get("TRACKER_PORT", "8001")),
        debug=os.environ.get("TRACKER_DEBUG", "").lower() == "true",
    )
