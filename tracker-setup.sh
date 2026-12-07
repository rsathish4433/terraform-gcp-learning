#!/bin/bash
# Terraform GCP Learning Tracker - Shell Helpers
# Add these to your ~/.bashrc or ~/.zshrc for quick tracking

# ============================================================================
# TRACKER SETUP AND HELPERS
# ============================================================================

# Path to learning directory
export LEARNING_DIR="/Users/apple/Documents/learning"
export TRACKER_SCRIPT="$LEARNING_DIR/tracker.py"
export INTERACTIVE_TRACKER="$LEARNING_DIR/interactive_tracker.py"
export DASHBOARD_GENERATOR="$LEARNING_DIR/dashboard_generator.py"

# ============================================================================
# 1. QUICK LOGGING COMMANDS
# ============================================================================

# Log day start
function day-start() {
    local day=$1
    local topic=$2
    if [ -z "$day" ] || [ -z "$topic" ]; then
        echo "Usage: day-start <day_number> <topic>"
        return 1
    fi
    python3 "$TRACKER_SCRIPT" daily --day "$day" --topic "$topic" --status in_progress --time 0 --notes "Starting Day $day"
}

# Log day completion
function day-complete() {
    local day=$1
    local notes=${2:-"Day completed"}
    if [ -z "$day" ]; then
        echo "Usage: day-complete <day_number> [notes]"
        return 1
    fi
    python3 "$TRACKER_SCRIPT" daily --day "$day" --topic "" --status completed --notes "$notes"
}

# Log exercise completion
function ex-done() {
    local day=$1
    local name=$2
    local time=${3:-0}
    if [ -z "$day" ] || [ -z "$name" ]; then
        echo "Usage: ex-done <day_number> <exercise_name> [time_in_minutes]"
        return 1
    fi
    python3 "$TRACKER_SCRIPT" exercise --day "$day" --name "$name" --status completed --time "$time"
}

# Log exercise in progress
function ex-start() {
    local day=$1
    local name=$2
    if [ -z "$day" ] || [ -z "$name" ]; then
        echo "Usage: ex-start <day_number> <exercise_name>"
        return 1
    fi
    python3 "$TRACKER_SCRIPT" exercise --day "$day" --name "$name" --status in_progress
}

# Log resource creation
function res-add() {
    local day=$1
    local type=$2
    local name=$3
    if [ -z "$day" ] || [ -z "$type" ] || [ -z "$name" ]; then
        echo "Usage: res-add <day_number> <resource_type> <resource_name>"
        return 1
    fi
    python3 "$TRACKER_SCRIPT" resource --day "$day" --type "$type" --name "$name"
}

# Log learning note
function note() {
    local day=$1
    local topic=$2
    local text=$3
    local importance=${4:-medium}
    if [ -z "$day" ] || [ -z "$topic" ] || [ -z "$text" ]; then
        echo "Usage: note <day_number> <topic> <text> [importance: low/medium/high]"
        return 1
    fi
    python3 "$TRACKER_SCRIPT" note --day "$day" --topic "$topic" --text "$text" --importance "$importance"
}

# Log GitHub commit
function commit-log() {
    local day=$1
    local message=$2
    if [ -z "$day" ] || [ -z "$message" ]; then
        echo "Usage: commit-log <day_number> <commit_message>"
        return 1
    fi
    # Get current commit hash
    local hash=$(git rev-parse --short HEAD)
    python3 "$TRACKER_SCRIPT" commit --day "$day" --hash "$hash" --message "$message"
}

# ============================================================================
# 2. PROGRESS VIEWING COMMANDS
# ============================================================================

# View overall progress
function progress() {
    python3 "$TRACKER_SCRIPT" progress
}

# View day details
function day-details() {
    local day=$1
    if [ -z "$day" ]; then
        echo "Usage: day-details <day_number>"
        return 1
    fi
    python3 "$TRACKER_SCRIPT" day --number "$day"
}

# Interactive tracker
function track() {
    python3 "$INTERACTIVE_TRACKER"
}

# Generate and open dashboard
function dashboard() {
    python3 "$DASHBOARD_GENERATOR"
    # Open in default browser (macOS)
    if [ "$(uname)" = "Darwin" ]; then
        open "$LEARNING_DIR/dashboard.html"
    # Open in browser (Linux)
    elif command -v xdg-open &> /dev/null; then
        xdg-open "$LEARNING_DIR/dashboard.html"
    else
        echo "Open dashboard manually: $LEARNING_DIR/dashboard.html"
    fi
}

# ============================================================================
# 3. WORKFLOW HELPERS
# ============================================================================

# Complete a full day workflow
function day-workflow() {
    local day=$1
    if [ -z "$day" ]; then
        echo "Usage: day-workflow <day_number>"
        return 1
    fi
    echo "Starting Day $day workflow..."
    day-start "$day" "Terraform for GCP - Day $day"
    echo "✅ Day started. Work through exercises and log them as you complete them."
    echo ""
    echo "Quick commands:"
    echo "  ex-start $day 'Exercise Name'    - Start an exercise"
    echo "  ex-done $day 'Exercise Name' 45  - Complete an exercise (45 min)"
    echo "  res-add $day compute_instance my-vm - Log a resource"
    echo "  note $day 'Topic' 'What you learned' high - Log a note"
    echo "  commit-log $day 'Your commit message' - Log a GitHub commit"
    echo "  day-details $day - View all activities for the day"
}

# Git commit with tracker logging
function gc() {
    local message=$1
    if [ -z "$message" ]; then
        echo "Usage: gc <commit_message>"
        return 1
    fi
    git add .
    git commit -m "$message"
    local hash=$(git rev-parse --short HEAD)
    echo "✅ Committed: $hash"
}

# ============================================================================
# 4. ANALYTICS AND REPORTING
# ============================================================================

# Show weekly summary
function week-summary() {
    local start_day=${1:-1}
    local end_day=${2:-7}
    echo "📊 Week Summary (Days $start_day-$end_day):"
    echo "=============================================="
    for ((day = start_day; day <= end_day; day++)); do
        echo ""
        day-details "$day" 2>/dev/null | head -20
    done
}

# Export progress to CSV
function export-progress() {
    local output=${1:-progress_export.csv}
    sqlite3 "$LEARNING_DIR/learning_progress.db" -header -csv \
        "SELECT * FROM daily_progress;" > "$output"
    echo "✅ Progress exported to: $output"
}

# ============================================================================
# 5. DATABASE QUERIES
# ============================================================================

# Query completed exercises
function completed-exercises() {
    sqlite3 "$LEARNING_DIR/learning_progress.db" \
        "SELECT day_number, exercise_name, time_to_complete_minutes FROM exercises WHERE status = 'completed' ORDER BY day_number;"
}

# Query all GCP resources by type
function resources-by-type() {
    sqlite3 "$LEARNING_DIR/learning_progress.db" \
        "SELECT resource_type, COUNT(*) as count FROM gcp_resources GROUP BY resource_type ORDER BY count DESC;"
}

# Query high-priority notes
function important-notes() {
    sqlite3 "$LEARNING_DIR/learning_progress.db" \
        "SELECT day_number, topic, note FROM learning_notes WHERE importance = 'high' ORDER BY day_number;"
}

# ============================================================================
# 6. QUICK REFERENCE
# ============================================================================

# Help menu
function tracker-help() {
    cat << 'EOF'
🎓 TERRAFORM GCP LEARNING TRACKER - QUICK REFERENCE

📌 DAILY LOGGING
  day-start <day> <topic>              Start a day
  day-complete <day> [notes]           Complete a day
  day-workflow <day>                   Run full day workflow

✍️  EXERCISE TRACKING
  ex-start <day> <name>                Start exercise
  ex-done <day> <name> [time]          Complete exercise

☁️  RESOURCE TRACKING
  res-add <day> <type> <name>          Log GCP resource

📝 NOTE TAKING
  note <day> <topic> <text> [importance]  Log note (importance: low/medium/high)

🔗 GIT INTEGRATION
  commit-log <day> <message>           Log commit with tracker
  gc <message>                         Commit and log to tracker

📊 PROGRESS VIEWING
  progress                             View overall progress
  day-details <day>                    View day summary
  track                                Interactive tracker
  dashboard                            Generate & open HTML dashboard

📈 ANALYTICS
  week-summary [start] [end]           Weekly summary
  completed-exercises                  List all completed exercises
  resources-by-type                    Count resources by type
  important-notes                      Show high-priority notes
  export-progress [file]               Export to CSV

ℹ️  OTHER
  tracker-help                         Show this help
  cd $LEARNING_DIR                     Go to learning directory

EXAMPLES:

Day 1 Workflow:
  $ day-start 1 "Terraform & GCP Basics"
  $ ex-start 1 "Setup authentication"
  $ ex-done 1 "Setup authentication" 45
  $ res-add 1 gcp_project "my-learning-project"
  $ note 1 "GCP Projects" "Every resource needs a project" high
  $ commit-log 1 "Day 1: Initial setup"
  $ day-complete 1 "Completed all exercises"
  $ day-details 1

Weekly Review:
  $ progress
  $ dashboard
  $ week-summary 1 7

EOF
}

# ============================================================================
# ALIASES FOR QUICK ACCESS
# ============================================================================

alias track-help="tracker-help"
alias learn-cd="cd $LEARNING_DIR"
alias open-tracker="cd $LEARNING_DIR && python3 tracker.py progress"

# ============================================================================
# INITIALIZATION MESSAGE
# ============================================================================

function tracker-init() {
    if [ ! -d "$LEARNING_DIR" ]; then
        echo "❌ Learning directory not found: $LEARNING_DIR"
        return 1
    fi

    echo "✅ Tracker functions loaded!"
    echo ""
    echo "🚀 Quick start:"
    echo "   day-start 1 'Your First Day Topic'"
    echo "   tracker-help                    (see all commands)"
    echo "   cd $LEARNING_DIR               (go to learning dir)"
    echo ""
}

# Initialize on load
tracker-init

# ============================================================================
# END OF TRACKER SETUP
# ============================================================================
