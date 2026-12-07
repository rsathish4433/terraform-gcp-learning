# Terraform GCP Learning Progress Tracker

A comprehensive tracking system to monitor your Terraform for GCP learning journey.

## 🎯 Features

✅ **Daily Progress Tracking** - Log what you learned each day  
✅ **GCP Resource Logging** - Track all resources created  
✅ **Exercise Completion** - Monitor exercise status and time  
✅ **Learning Notes** - Capture important concepts and tips  
✅ **GitHub Integration** - Link commits to your learning  
✅ **Progress Dashboard** - View overall and daily progress  
✅ **Activity Reports** - Generate detailed reports  

## 🚀 Quick Start

### Installation

1. The tracker uses Python 3.7+ and SQLite (built-in)
2. Make the script executable:

```bash
chmod +x tracker.py
```

### Database Initialization

The database is automatically created on first run.

## 📝 Usage Examples

### Log Daily Progress

```bash
python3 tracker.py daily \
  --day 1 \
  --topic "Terraform & GCP Basics" \
  --status in_progress \
  --time 120 \
  --notes "Set up gcloud CLI and learned basics of Terraform workflow"
```

Mark a day as completed:

```bash
python3 tracker.py daily \
  --day 1 \
  --topic "Terraform & GCP Basics" \
  --status completed \
  --time 180 \
  --notes "Successfully authenticated with GCP. Ready for Day 2."
```

### Log GCP Resource Creation

After creating a resource, log it:

```bash
python3 tracker.py resource \
  --day 3 \
  --type "compute_instance" \
  --name "web-server-01" \
  --id "projects/my-project/zones/us-central1-a/instances/web-server-01" \
  --project "my-gcp-project" \
  --notes "Created VM with 2 vCPUs and 4GB memory"
```

### Log Exercise Completion

```bash
python3 tracker.py exercise \
  --day 1 \
  --name "Create GCP authentication" \
  --status completed \
  --code "day-01-basics/main.tf" \
  --commit "a1b2c3d" \
  --time 45 \
  --issues "Had to clear gcloud credentials cache"
```

Track multiple exercises per day:

```bash
python3 tracker.py exercise \
  --day 3 \
  --name "Create compute instance with custom network" \
  --status completed \
  --code "day-03-basics/compute.tf" \
  --commit "e4f5g6h" \
  --time 90

python3 tracker.py exercise \
  --day 3 \
  --name "Configure firewall rules" \
  --status completed \
  --code "day-03-basics/firewall.tf" \
  --commit "i7j8k9l" \
  --time 60
```

### Add Learning Notes

```bash
python3 tracker.py note \
  --day 2 \
  --topic "Variable Precedence" \
  --text "Environment variables override tfvars file. Order: CLI > env vars > tfvars > defaults" \
  --category "concept" \
  --importance high
```

Add troubleshooting notes:

```bash
python3 tracker.py note \
  --day 5 \
  --topic "GCS Backend State Locking" \
  --text "Ensure GCS bucket has versioning enabled for proper state locking" \
  --category "troubleshooting" \
  --importance high
```

### Log GitHub Commits

```bash
python3 tracker.py commit \
  --day 1 \
  --hash "abc123def456" \
  --message "Day 1: Setup Terraform and GCP authentication" \
  --files 3
```

### View Progress Reports

**Overall Progress:**

```bash
python3 tracker.py progress
```

**Day-Specific Details:**

```bash
python3 tracker.py day --number 1
```

## 📊 Tracking Data Structure

### Daily Progress
Tracks the main topic and overall status for each day:
- Day number
- Date
- Topic covered
- Status (pending/in_progress/completed)
- Time spent (minutes)
- Notes

### GCP Resources
Every resource you create is logged:
- Day and date
- Resource type (compute_instance, vpc, etc.)
- Resource name and ID
- GCP Project ID
- Status (active/deleted)
- Notes

### Exercises
Track completion and time for exercises:
- Day number
- Exercise name
- Status
- Link to code
- Associated git commit
- Issues faced and solutions
- Time to complete

### Learning Notes
Capture important concepts:
- Day and date
- Topic
- Note content
- Category (concept/troubleshooting/tip/etc.)
- Importance level (low/medium/high)

### GitHub Commits
Link your learning to code:
- Day and date
- Commit hash
- Commit message
- Number of files changed

## 🎯 Daily Tracking Workflow

Here's a recommended workflow for each day:

### Morning
```bash
python3 tracker.py daily \
  --day X \
  --topic "Today's topic" \
  --status in_progress \
  --time 0 \
  --notes "Starting Day X"
```

### During Learning
As you complete exercises:
```bash
python3 tracker.py exercise --day X --name "Exercise 1" --status completed --code path/to/code --commit hash --time 45
python3 tracker.py resource --day X --type "resource_type" --name "resource_name" --id "id" --notes "Details"
python3 tracker.py note --day X --topic "Concept" --text "What you learned" --importance high
```

After commits:
```bash
python3 tracker.py commit --day X --hash "abc123" --message "Exercise completed" --files 3
```

### End of Day
```bash
python3 tracker.py daily \
  --day X \
  --topic "Today's topic" \
  --status completed \
  --time 180 \
  --notes "Summary of what was learned"
```

### Weekly Review
```bash
python3 tracker.py progress
```

## 📈 Sample Output

### Progress Report
```
============================================================
📊 TERRAFORM GCP LEARNING PROGRESS REPORT
============================================================
Days Logged:              5
Exercises Completed:      12/15
Completion Rate:          80.0%
Total Time Invested:      25.5 hours
GCP Resources Created:    18
GitHub Commits:           8
============================================================
```

### Day Details Report
```
============================================================
📅 DAY 1 DETAILS
============================================================

📌 Daily Progress:
   Topic: Terraform & GCP Basics
   Status: completed
   Time Spent: 180 minutes
   Notes: Successfully authenticated with GCP

✍️  Exercises (2):
   - Create GCP authentication (completed)
     Code: day-01-basics/main.tf
   - Configure provider (completed)
     Code: day-01-basics/provider.tf

☁️  GCP Resources (1):
   - gcp_project: my-learning-project (Org ID: 123456789)

📝 Learning Notes (3):
   - [high] Terraform Workflow: terraform write, plan, apply, destroy
   - [high] GCP Projects: Foundation for all resources
   - [medium] Terraform State: Tracks infrastructure state

🔗 GitHub Commits (2):
   - a1b2c3d: Day 1: Initial setup and authentication
   - d4e5f6g: Day 1: Add provider configuration

============================================================
```

## 🗄️ Database Schema

The tracker uses SQLite with the following tables:

```sql
-- Daily tracking
daily_progress (id, day_number, date, topic, status, time_spent_minutes, notes, created_at, updated_at)

-- Resource tracking
gcp_resources (id, day_number, date, resource_type, resource_name, resource_id, status, project_id, notes, created_at)

-- Exercise tracking
exercises (id, day_number, date, exercise_name, status, code_link, git_commit, issues_faced, resolution, time_to_complete_minutes, created_at, updated_at)

-- Note tracking
learning_notes (id, day_number, date, topic, note, category, importance, created_at)

-- Commit tracking
github_commits (id, day_number, date, commit_hash, commit_message, file_changes, created_at)
```

## 💡 Tips

1. **Daily Consistency**: Log at the end of each day while memories are fresh
2. **Be Specific**: Include resource IDs and commit hashes for reference
3. **Track Issues**: Log problems and solutions for future reference
4. **Weekly Reviews**: Use `progress` command to review weekly
5. **GitHub Integration**: Always link commits to your learning days
6. **Time Tracking**: Track time to understand your learning pace
7. **Priority Notes**: Mark high-importance notes for quick reference

## 🔍 Querying the Database Directly

For advanced queries, you can query the SQLite database directly:

```bash
# View all exercises for a day
sqlite3 learning_progress.db "SELECT * FROM exercises WHERE day_number = 1;"

# View all GCP resources created
sqlite3 learning_progress.db "SELECT resource_type, COUNT(*) FROM gcp_resources GROUP BY resource_type;"

# View high-priority notes
sqlite3 learning_progress.db "SELECT day_number, topic, note FROM learning_notes WHERE importance = 'high';"

# View completion rate
sqlite3 learning_progress.db "SELECT day_number, status FROM daily_progress ORDER BY day_number;"
```

## 📱 Automation Ideas

You can create shell aliases or scripts to speed up logging:

**Create `.tracker-aliases.sh`:**

```bash
# Log day start
alias day-start='python3 ~/learning/tracker.py daily --status in_progress'

# Log exercise done
function ex-done() {
  python3 ~/learning/tracker.py exercise --day "$1" --name "$2" --status completed --time "$3"
}

# Log resource created
function res-add() {
  python3 ~/learning/tracker.py resource --day "$1" --type "$2" --name "$3"
}

# View progress
alias progress='python3 ~/learning/tracker.py progress'
```

Then source it: `source ~/.tracker-aliases.sh`

## 📧 Export Data

To export tracking data for reports:

```bash
# Export to CSV
sqlite3 -header -csv learning_progress.db "SELECT * FROM daily_progress;" > progress.csv

# Export exercises
sqlite3 -header -csv learning_progress.db "SELECT * FROM exercises;" > exercises.csv

# Export resources
sqlite3 -header -csv learning_progress.db "SELECT * FROM gcp_resources;" > resources.csv
```

## 🆘 Troubleshooting

**Database locked error:**
- Another process is accessing the database, wait a moment and retry

**Permission denied:**
- Make script executable: `chmod +x tracker.py`
- Run with python3: `python3 tracker.py ...`

**Command not found:**
- Ensure Python 3.7+ is installed: `python3 --version`
- Run from the correct directory where tracker.py is located

## 📚 Integration with Learning Plan

This tracker pairs perfectly with the main `TERRAFORM_GCP_LEARNING_PLAN.md`. For each day:

1. Read the day's objectives
2. Work through the exercises
3. Log your progress: `python3 tracker.py daily --day X ...`
4. Log each exercise: `python3 tracker.py exercise --day X ...`
5. Log GCP resources: `python3 tracker.py resource --day X ...`
6. Capture insights: `python3 tracker.py note --day X ...`
7. Commit to GitHub and log: `python3 tracker.py commit --day X ...`
8. Review weekly: `python3 tracker.py progress`

---

**Happy Learning! Track your progress! 🚀**
