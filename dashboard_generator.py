#!/usr/bin/env python3
"""
Terraform GCP Learning Progress Dashboard
Generates an HTML dashboard to visualize learning progress
"""

import sqlite3
import json
from datetime import datetime
from pathlib import Path


class DashboardGenerator:
    def __init__(self, db_path="learning_progress.db"):
        self.db_path = db_path

    def get_progress_data(self):
        """Fetch all progress data from database"""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()

        # Get summary stats
        cursor.execute("SELECT COUNT(DISTINCT day_number) FROM daily_progress")
        total_days = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM exercises WHERE status = 'completed'")
        completed_exercises = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM exercises")
        total_exercises = cursor.fetchone()[0]

        cursor.execute("SELECT SUM(time_spent_minutes) FROM daily_progress")
        total_time = (cursor.fetchone()[0] or 0) / 60  # Convert to hours

        cursor.execute("SELECT COUNT(*) FROM gcp_resources")
        total_resources = cursor.fetchone()[0]

        cursor.execute("SELECT COUNT(*) FROM github_commits")
        total_commits = cursor.fetchone()[0]

        cursor.execute(
            "SELECT COUNT(*) FROM learning_notes WHERE importance = 'high'"
        )
        high_priority_notes = cursor.fetchone()[0]

        # Get daily breakdown
        cursor.execute(
            """
            SELECT day_number, status, COUNT(*) 
            FROM daily_progress 
            GROUP BY day_number, status 
            ORDER BY day_number
            """
        )
        daily_breakdown = cursor.fetchall()

        # Get resource breakdown
        cursor.execute(
            """
            SELECT resource_type, COUNT(*) 
            FROM gcp_resources 
            GROUP BY resource_type 
            ORDER BY COUNT(*) DESC
            """
        )
        resource_breakdown = cursor.fetchall()

        # Get recent activities
        cursor.execute(
            """
            SELECT 'exercise' as type, day_number, exercise_name as name, status, created_at
            FROM exercises
            UNION ALL
            SELECT 'resource' as type, day_number, resource_name as name, status, created_at
            FROM gcp_resources
            UNION ALL
            SELECT 'commit' as type, day_number, commit_message as name, 'committed' as status, created_at
            FROM github_commits
            ORDER BY created_at DESC
            LIMIT 10
            """
        )
        recent_activities = cursor.fetchall()

        conn.close()

        return {
            "total_days": total_days,
            "completed_exercises": completed_exercises,
            "total_exercises": total_exercises,
            "completion_percentage": (
                (completed_exercises / total_exercises * 100) if total_exercises > 0 else 0
            ),
            "total_time_hours": round(total_time, 1),
            "total_resources": total_resources,
            "total_commits": total_commits,
            "high_priority_notes": high_priority_notes,
            "daily_breakdown": daily_breakdown,
            "resource_breakdown": resource_breakdown,
            "recent_activities": recent_activities,
        }

    def generate_html(self):
        """Generate HTML dashboard"""
        data = self.get_progress_data()

        # Build daily progress chart data
        days_dict = {}
        for day, status, count in data["daily_breakdown"]:
            if day not in days_dict:
                days_dict[day] = {"pending": 0, "in_progress": 0, "completed": 0}
            days_dict[day][status] = count

        daily_labels = sorted(days_dict.keys())
        daily_pending = [days_dict[d].get("pending", 0) for d in daily_labels]
        daily_in_progress = [days_dict[d].get("in_progress", 0) for d in daily_labels]
        daily_completed = [days_dict[d].get("completed", 0) for d in daily_labels]

        # Build resource breakdown chart data
        resource_types = [r[0] for r in data["resource_breakdown"]]
        resource_counts = [r[1] for r in data["resource_breakdown"]]

        # Build recent activities HTML
        activities_html = ""
        for activity in data["recent_activities"]:
            activity_type, day, name, status, created_at = activity
            icon = {
                "exercise": "✍️",
                "resource": "☁️",
                "commit": "🔗",
            }.get(activity_type, "📌")

            activities_html += f"""
            <div class="activity-item">
                <div class="activity-icon">{icon}</div>
                <div class="activity-info">
                    <div class="activity-name">Day {day}: {name[:60]}</div>
                    <div class="activity-meta">{activity_type.title()} • {created_at[:10]}</div>
                </div>
                <div class="activity-status {status}">{status}</div>
            </div>
            """

        html_content = f"""
        <!DOCTYPE html>
        <html lang="en">
        <head>
            <meta charset="UTF-8">
            <meta name="viewport" content="width=device-width, initial-scale=1.0">
            <title>Terraform GCP Learning Progress</title>
            <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
            <style>
                * {{
                    margin: 0;
                    padding: 0;
                    box-sizing: border-box;
                }}

                body {{
                    font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, Cantarell, sans-serif;
                    background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
                    min-height: 100vh;
                    padding: 20px;
                }}

                .container {{
                    max-width: 1400px;
                    margin: 0 auto;
                }}

                .header {{
                    text-align: center;
                    color: white;
                    margin-bottom: 40px;
                }}

                .header h1 {{
                    font-size: 2.5em;
                    margin-bottom: 10px;
                }}

                .header p {{
                    font-size: 1.1em;
                    opacity: 0.9;
                }}

                .stats-grid {{
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
                    gap: 20px;
                    margin-bottom: 40px;
                }}

                .stat-card {{
                    background: white;
                    border-radius: 12px;
                    padding: 24px;
                    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                    transition: transform 0.3s ease, box-shadow 0.3s ease;
                }}

                .stat-card:hover {{
                    transform: translateY(-5px);
                    box-shadow: 0 12px 24px rgba(0, 0, 0, 0.15);
                }}

                .stat-value {{
                    font-size: 2.5em;
                    font-weight: bold;
                    color: #667eea;
                    margin-bottom: 8px;
                }}

                .stat-label {{
                    color: #666;
                    font-size: 0.95em;
                    text-transform: uppercase;
                    letter-spacing: 1px;
                }}

                .progress-bar {{
                    width: 100%;
                    height: 8px;
                    background: #e0e0e0;
                    border-radius: 4px;
                    margin-top: 12px;
                    overflow: hidden;
                }}

                .progress-fill {{
                    height: 100%;
                    background: linear-gradient(90deg, #667eea, #764ba2);
                    border-radius: 4px;
                    transition: width 0.3s ease;
                }}

                .charts-grid {{
                    display: grid;
                    grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
                    gap: 20px;
                    margin-bottom: 40px;
                }}

                .chart-card {{
                    background: white;
                    border-radius: 12px;
                    padding: 24px;
                    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                }}

                .chart-card h3 {{
                    color: #333;
                    margin-bottom: 20px;
                    font-size: 1.3em;
                }}

                .activities {{
                    background: white;
                    border-radius: 12px;
                    padding: 24px;
                    box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
                }}

                .activities h3 {{
                    color: #333;
                    margin-bottom: 20px;
                    font-size: 1.3em;
                }}

                .activity-item {{
                    display: flex;
                    align-items: center;
                    padding: 16px;
                    border-bottom: 1px solid #eee;
                    gap: 16px;
                }}

                .activity-item:last-child {{
                    border-bottom: none;
                }}

                .activity-icon {{
                    font-size: 1.5em;
                }}

                .activity-info {{
                    flex: 1;
                }}

                .activity-name {{
                    font-weight: 600;
                    color: #333;
                    margin-bottom: 4px;
                }}

                .activity-meta {{
                    font-size: 0.85em;
                    color: #999;
                }}

                .activity-status {{
                    padding: 4px 12px;
                    border-radius: 20px;
                    font-size: 0.85em;
                    font-weight: 600;
                    text-transform: capitalize;
                }}

                .activity-status.completed {{
                    background: #c8e6c9;
                    color: #2e7d32;
                }}

                .activity-status.in_progress {{
                    background: #bbdefb;
                    color: #1565c0;
                }}

                .activity-status.pending {{
                    background: #ffe0b2;
                    color: #e65100;
                }}

                .activity-status.committed {{
                    background: #c8e6c9;
                    color: #2e7d32;
                }}

                .footer {{
                    text-align: center;
                    color: white;
                    margin-top: 40px;
                    padding-top: 20px;
                    border-top: 1px solid rgba(255, 255, 255, 0.2);
                }}

                .footer p {{
                    opacity: 0.8;
                }}

                @media (max-width: 768px) {{
                    .header h1 {{
                        font-size: 1.8em;
                    }}

                    .charts-grid {{
                        grid-template-columns: 1fr;
                    }}
                }}
            </style>
        </head>
        <body>
            <div class="container">
                <div class="header">
                    <h1>🚀 Terraform GCP Learning Progress</h1>
                    <p>Your learning journey at a glance</p>
                </div>

                <div class="stats-grid">
                    <div class="stat-card">
                        <div class="stat-value">{data["total_days"]}</div>
                        <div class="stat-label">Days Logged</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value">{data["completed_exercises"]}/{data["total_exercises"]}</div>
                        <div class="stat-label">Exercises</div>
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: {data["completion_percentage"]}%"></div>
                        </div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value">{data["total_time_hours"]}</div>
                        <div class="stat-label">Hours Invested</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value">{data["total_resources"]}</div>
                        <div class="stat-label">GCP Resources</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value">{data["total_commits"]}</div>
                        <div class="stat-label">GitHub Commits</div>
                    </div>
                    <div class="stat-card">
                        <div class="stat-value">{data["high_priority_notes"]}</div>
                        <div class="stat-label">Important Notes</div>
                    </div>
                </div>

                <div class="charts-grid">
                    <div class="chart-card">
                        <h3>📈 Daily Progress</h3>
                        <canvas id="dailyChart"></canvas>
                    </div>
                    <div class="chart-card">
                        <h3>☁️ GCP Resources by Type</h3>
                        <canvas id="resourceChart"></canvas>
                    </div>
                </div>

                <div class="activities">
                    <h3>📌 Recent Activities</h3>
                    {activities_html}
                </div>

                <div class="footer">
                    <p>Generated on {datetime.now().strftime("%Y-%m-%d %H:%M:%S")}</p>
                    <p>Keep learning, keep building! 🎓</p>
                </div>
            </div>

            <script>
                // Daily Progress Chart
                const dailyCtx = document.getElementById('dailyChart').getContext('2d');
                new Chart(dailyCtx, {{
                    type: 'bar',
                    data: {{
                        labels: {json.dumps(daily_labels)},
                        datasets: [
                            {{
                                label: 'Completed',
                                data: {json.dumps(daily_completed)},
                                backgroundColor: '#66bb6a',
                                borderRadius: 4,
                            }},
                            {{
                                label: 'In Progress',
                                data: {json.dumps(daily_in_progress)},
                                backgroundColor: '#42a5f5',
                                borderRadius: 4,
                            }},
                            {{
                                label: 'Pending',
                                data: {json.dumps(daily_pending)},
                                backgroundColor: #ffb74d',
                                borderRadius: 4,
                            }}
                        ]
                    }},
                    options: {{
                        responsive: true,
                        maintainAspectRatio: true,
                        scales: {{
                            y: {{
                                beginAtZero: true,
                                stacked: true,
                            }},
                            x: {{
                                stacked: true,
                            }}
                        }},
                        plugins: {{
                            legend: {{
                                position: 'bottom',
                            }}
                        }}
                    }}
                }});

                // Resource Chart
                const resourceCtx = document.getElementById('resourceChart').getContext('2d');
                new Chart(resourceCtx, {{
                    type: 'doughnut',
                    data: {{
                        labels: {json.dumps(resource_types)},
                        datasets: [{{
                            data: {json.dumps(resource_counts)},
                            backgroundColor: [
                                '#667eea',
                                '#764ba2',
                                '#f093fb',
                                '#4facfe',
                                '#00f2fe',
                                '#43e97b',
                                '#fa709a',
                                '#fee140',
                                '#30b0fe',
                                '#a8edea',
                            ],
                            borderWidth: 2,
                            borderColor: '#fff',
                        }}]
                    }},
                    options: {{
                        responsive: true,
                        maintainAspectRatio: true,
                        plugins: {{
                            legend: {{
                                position: 'bottom',
                            }}
                        }}
                    }}
                }});
            </script>
        </body>
        </html>
        """

        return html_content

    def save_dashboard(self, output_path="dashboard.html"):
        """Generate and save dashboard HTML"""
        html = self.generate_html()
        with open(output_path, "w") as f:
            f.write(html)
        print(f"✅ Dashboard generated: {output_path}")
        print(f"📊 Open in browser: file://{Path(output_path).absolute()}")


if __name__ == "__main__":
    generator = DashboardGenerator()
    generator.save_dashboard()
