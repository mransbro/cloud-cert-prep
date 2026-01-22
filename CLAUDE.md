# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A terminal-based study tool for AWS certification exams (Solutions Architect Professional, Data Engineer Associate, CloudOps Engineer Associate, Advanced Networking Specialty, Security Specialty). Built with Python and Rich for styled terminal UI.

## Development Commands

### Setup
```bash
# Create and activate virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Running the Application
```bash
python src/main.py          # Launch interactive quiz
python src/coverage.py      # Generate coverage report (writes coverage.md)
python src/coverage.py --stdout  # Print coverage to console
```

## Architecture

### Project Structure

```
aws_questions/
├── src/                    # Python source code
│   ├── __init__.py
│   ├── main.py            # Entry point
│   ├── models.py          # Data models
│   ├── quiz.py            # Quiz logic
│   ├── ui.py              # Rich UI components
│   ├── progress.py        # Spaced repetition
│   ├── settings.py        # User preferences
│   ├── ai_review.py       # OpenAI integration
│   └── coverage.py        # Coverage report generator
├── questions/              # JSON question banks by exam
├── progress.json           # User progress data (auto-created)
├── settings.json           # User settings (auto-created)
└── requirements.txt
```

### Core Components

**Entry Point (`src/main.py`)**
- Main application loop with menu navigation
- Orchestrates quiz sessions by calling UI and quiz modules
- Handles three navigation modes: by_topic, by_exam, and mixed
- Loads settings and manages theme preferences

**Data Models (`src/models.py`)**
- `QuickQuestion`: Multiple choice questions with options, answer index, and explanation
- `ArchitectScenario`: Complex scenarios with situation, requirements, solution, and key points
- `TopicData`: Container for quick questions and scenarios from a single JSON file
- `EXAM_COLORS`: Color scheme mapping (networking=blue, security=red, architect=orange1, data_engineer=green, cloudops=cyan, mixed=magenta)

**Quiz Logic (`src/quiz.py`)**
- `discover_topics()`: Scans `questions/` directory recursively for JSON files
- `load_topic()` / `load_multiple_topics()`: Parse JSON into TopicData objects
- `merge_topics()`: Combine multiple topics for mixed quizzes
- `run_quick_quiz()`: Execute multiple choice question sessions with spaced repetition
- `run_scenarios()`: Execute architect scenario sessions with optional AI review

**UI Components (`src/ui.py`)**
- Rich-based terminal UI with panels, tables, and styled text
- Color-coded by exam type throughout the interface
- Menu systems: main_menu, topic_menu, exam_menu, mode_menu, settings_menu
- Question display: `display_question()` for quick questions, `display_scenario_intro()` and `display_scenario_solution()` for scenarios
- Results: `show_result()`, `show_quiz_summary()`, `show_scenarios_complete()`
- Progress visualization: `show_progress_stats()` displays spaced repetition stats by topic

**Progress Tracking (`src/progress.py`)**
- `ProgressTracker`: Manages spaced repetition using `progress.json`
- `QuestionProgress`: Tracks consecutive_correct, total_attempts, accuracy, next_review date
- `generate_question_id()`: Creates stable MD5-based IDs from question text + topic
- Spaced repetition intervals: [0, 1, 3, 7, 14, 30] days based on consecutive correct answers
- `get_due_questions()`: Returns questions sorted by review priority (most overdue first)

**Settings Management (`src/settings.py`)**
- `Settings` dataclass: theme, ai_enabled, ai_model, ai_api_key
- Persisted to `settings.json` in project root
- Settings can store optional OpenAI API key; falls back to OPENAI_API_KEY env var

**AI Review (`src/ai_review.py`)**
- Optional OpenAI-powered review for architect scenario responses
- `review_architect_answer()`: Sends scenario context + user response to OpenAI
- AI acts as "principal cloud architect" providing feedback on correctness, trade-offs, security, performance, cost
- Returns structured markdown with Summary, Strengths, Gaps/Risks, Improvements, Verdict

### Data Flow

1. **Startup**: Load settings → Set theme → Display main menu
2. **Topic Selection**: User chooses navigation mode (by_topic, by_exam, or mixed) → Select topics → Load JSON files → Parse into TopicData
3. **Mode Selection**: User chooses "quick" (multiple choice) or "scenarios" (architect problems)
4. **Quiz Session**:
   - For quick questions: Display question → Collect answer → Show result + explanation → Record for spaced repetition
   - For scenarios: Display situation + requirements → (Optional) Collect user response → AI review → Reveal solution → Self-rating for spaced repetition
5. **Spaced Repetition**: Questions/scenarios are prioritized by due date, with overdue items appearing first

### Question File Structure

JSON files in `questions/<exam_type>/<topic>.json`:
```json
{
  "topic": "Topic Name",
  "exam": "networking|security|architect|data_engineer|cloudops|data|associate",
  "questions": [
    {
      "type": "quick",
      "question": "Question text?",
      "options": ["A", "B", "C", "D"],
      "answer": 0,  // 0-based index
      "explanation": "Why this is correct..."
    },
    {
      "type": "scenario",
      "situation": "Business context...",
      "requirements": ["Req 1", "Req 2"],
      "solution": "Recommended approach...",
      "key_points": ["Key 1", "Key 2"]
    }
  ]
}
```

### File Organization

- **src/**: All Python source code
- **questions/**: Exam-specific subdirectories (architect/, networking/, security/, data_engineer/, cloudops/, data/, associate/)
- **File naming convention**: Product-focused files use product name (vpc.json, iam.json), exam-focused use domain name (disaster_recovery.json, hybrid_connectivity.json)
- New JSON files are auto-discovered on startup
- **Progress data**: `progress.json` (auto-created, tracks spaced repetition state)
- **User settings**: `settings.json` (auto-created on first settings change)

## Content Philosophy

The codebase supports two types of questions:

1. **Product-Focused** (vpc.json, s3.json): Deep technical knowledge of specific services, limits, features, internal mechanics
2. **Exam-Focused Scenarios** (disaster_recovery.json, migration_strategies.json): Complex multi-service architecture problems

When adding questions, consider which gap you're filling. New contributors should maintain this balance.

## Scenario Quality Guidelines

Scenarios are the most valuable learning tool in this system. They should simulate real-world architectural decisions and challenge the learner to think through trade-offs. This section defines quality standards for scenario questions.

### Anatomy of a Good Scenario

A scenario has four components: **situation**, **requirements**, **solution**, and **key_points**. Each serves a distinct purpose.

#### 1. Situation (The "Story")

The situation should paint a realistic picture that gives the learner context for making decisions.

**Must include:**
- **Who**: Company type, team, or role (e.g., "A financial services company", "An operations team at a healthcare startup")
- **What**: The system or application involved (e.g., "trading platform", "patient records system", "e-commerce checkout")
- **Why now**: The trigger - incident, audit finding, growth, migration, new requirement
- **Constraints**: Existing infrastructure, compliance requirements, budget concerns, timeline pressures

**Good situation example:**
```
"A financial services company runs a trading platform across us-east-1 (primary) and us-west-2 (DR). 
After a recent incident where an engineer accidentally failed over to an unprepared DR region during 
a minor outage, leadership mandates that all future regional failovers must be deliberate, auditable, 
and prevented if the target region isn't fully ready. The compliance team requires a clear audit trail 
of who initiated failover and when, and the operations team wants guardrails that prevent failover if 
database replication lag exceeds 30 seconds or if the DR region's Auto Scaling groups haven't reached 
minimum capacity."
```

**Bad situation example:**
```
"A mission-critical application needs controlled, audited regional failover with guardrails."
```

**Why the bad example fails:**
- No company context (who cares about this?)
- No specific system (what are we protecting?)
- No trigger (why are we solving this now?)
- No constraints (what makes this hard?)
- Reads like a feature description, not a problem

#### 2. Requirements (The "Constraints")

Requirements should add NEW information beyond the situation. They define success criteria and constraints that shape the solution.

**Must include:**
- **Specific, testable criteria** - Numbers, thresholds, or clear yes/no conditions
- **Non-functional requirements** - Performance, security, compliance, cost considerations
- **Constraints that force trade-offs** - These make the learner think

**Good requirements example:**
```json
"requirements": [
  "Human-controlled failover decisions (no automatic region failover)",
  "Audit trail of all failover actions with timestamps and identity",
  "Pre-failover validation that DR database replication is current",
  "Pre-failover validation that DR compute capacity is ready",
  "Ability to prevent failover if readiness checks fail"
]
```

**Bad requirements example:**
```json
"requirements": [
  "Controlled failover",
  "Audit trail",
  "Readiness validation"
]
```

**Why the bad example fails:**
- Just restates words from the situation
- No specific criteria (what does "controlled" mean?)
- No testable conditions
- Doesn't help the learner understand what "done" looks like

#### 3. Solution (The "Answer")

The solution should explain WHAT to build and WHY each component is needed. It connects AWS services to the requirements.

**Must include:**
- **Specific AWS services** in bold (e.g., **Route 53 ARC**, **Transit Gateway**)
- **How services connect** - The architecture, not just a list
- **Why each component** - Link back to requirements
- **Configuration details** that matter for the exam

**Good solution example:**
```
"Implement **Route 53 ARC** with a **recovery group** containing both regions. Configure 
**readiness checks** against the DR region's RDS replica (checking replication lag via CloudWatch) 
and Auto Scaling groups (checking InService instance count). Create **routing controls** in a 
**cluster** to toggle traffic between regions - the cluster spans multiple AZs for control plane 
resilience. Use **safety rules** to prevent both routing controls from being disabled simultaneously. 
IAM policies restrict who can toggle routing controls, and **CloudTrail** captures all ARC API calls 
for the audit trail."
```

**Bad solution example:**
```
"Use **Route 53 ARC** with **routing controls**, **readiness checks**, and **recovery groups** 
to orchestrate and audit failover decisions."
```

**Why the bad example fails:**
- Just lists features without explaining how they connect
- Doesn't explain WHY each component is needed
- No configuration details
- Doesn't teach architecture - just names services

#### 4. Key Points (The "Takeaways")

Key points should be memorable insights the learner can recall during the exam. They're the "aha moments" that distinguish experts from beginners.

**Must include:**
- **Exam-relevant details** - Limits, gotchas, common mistakes
- **Decision criteria** - When to use this vs alternatives
- **Operational insights** - What matters in production

**Good key_points example:**
```json
"key_points": [
  "Recovery groups define the scope of resources ARC monitors for readiness",
  "Readiness checks can validate CloudWatch alarms, Auto Scaling health, and resource quotas",
  "Safety rules prevent dangerous configurations like disabling all routing controls",
  "Routing control changes are captured in CloudTrail for compliance",
  "ARC clusters should span multiple AZs to ensure control plane availability during regional issues"
]
```

**Bad key_points example:**
```json
"key_points": [
  "ARC provides guardrails for failover",
  "Readiness checks prevent unsafe failover",
  "Routing controls enable deliberate traffic shifting"
]
```

**Why the bad example fails:**
- Generic statements that could come from marketing material
- No specific details a learner couldn't guess
- Nothing memorable or exam-relevant

### Quality Checklist for Scenarios

Use this checklist when reviewing or creating scenarios:

| Component | Question to Ask | Red Flag |
|-----------|-----------------|----------|
| Situation | Can I picture this company and their problem? | Single sentence, no company context |
| Situation | Is there a clear trigger (why now)? | Sounds like a feature request |
| Situation | Are there specific constraints? | No numbers, timelines, or compliance needs |
| Requirements | Do they add info beyond the situation? | Requirements just restate situation words |
| Requirements | Are they testable/specific? | Vague words like "secure", "fast", "reliable" |
| Requirements | Do they force trade-offs? | All requirements point to one obvious answer |
| Solution | Does it explain WHY each service? | Just lists services without connecting them |
| Solution | Are there configuration details? | Could apply to any scenario |
| Key Points | Would an expert say "yes, that's important"? | Generic statements from documentation |
| Key Points | Are there specific numbers/limits? | No concrete details |

### Common Anti-Patterns

**1. The Feature Description**
```
"A company needs to connect VPCs across accounts."
```
This describes what a service does, not a problem to solve.

**2. The Requirement Echo**
```
Situation: "...needs high availability..."
Requirements: ["High availability", "Redundancy", "Failover"]
```
Requirements should add specifics, not echo the situation.

**3. The Service List**
```
Solution: "Use Transit Gateway, Direct Connect, and VPN."
```
This lists services without explaining the architecture or why each is needed.

**4. The Marketing Key Point**
```
"Service X provides enterprise-grade reliability."
```
This teaches nothing. Key points should have specific, memorable details.

**5. The Missing Stakes**
```
"A company wants to improve their network."
```
Why? What happens if they don't? What's the cost of getting it wrong?

### Scenario Complexity Levels

Not all scenarios need the same depth. Match complexity to the topic:

| Level | When to Use | Situation Length | Requirements |
|-------|-------------|------------------|--------------|
| **Basic** | Single-service features | 2-3 sentences | 3-4 specific items |
| **Intermediate** | Multi-service integration | 4-6 sentences | 4-5 items with trade-offs |
| **Advanced** | Architecture decisions, migrations | 6-10 sentences with history | 5-6 items including constraints |

Most networking exam scenarios should be **Intermediate** or **Advanced** since the exam tests architectural judgment, not just service knowledge.

## Key Implementation Details

- **Spaced Repetition**: Uses SM-2-inspired algorithm with fixed intervals [0, 1, 3, 7, 14, 30] days
- **Question IDs**: Generated via MD5 hash of `{topic}:{question_text}`, truncated to 12 chars for stability across sessions
- **AI Integration**: Optional OpenAI API for scenario review; requires OPENAI_API_KEY env var or stored in settings
- **Theme Support**: Dark/light mode persisted in settings.json
- **Color Coding**: Every UI element uses exam-specific colors for visual consistency
- **Menu Navigation**: All menus return None on quit/back, specific values on selection
- **Progress Stats**: Global and per-topic views with accuracy, due count, mastery (3+ consecutive correct)

## Dependencies

- `rich>=13.0.0`: Terminal UI (panels, tables, styled text, prompts)
- `openai`: Optional AI review for architect scenarios
