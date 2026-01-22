# AWS Certification Study CLI

A beautiful terminal-based study tool for AWS certification exams, built with Python and [Rich](https://rich.readthedocs.io/).

## Content Library

> **1,800+ study items** across 5 AWS certifications

| Content Type | Count | Description |
|--------------|-------|-------------|
| **Quick Questions** | 1,329 | Multiple choice with detailed explanations |
| **Architect Scenarios** | 448 | Real-world problems with solutions |
| **Hands-on Labs** | 70 | Step-by-step AWS exercises |

### Coverage by Exam

| Certification | Questions | Scenarios | Labs |
|---------------|-----------|-----------|------|
| Solutions Architect Professional | 253 | 105 | 17 |
| Security Specialty | 253 | 94 | 13 |
| Advanced Networking Specialty | 220 | 79 | 14 |
| Data Engineer Associate | 200 | 50 | 11 |
| CloudOps/SysOps Associate | 168 | 41 | 15 |

All labs focus on **affordable, accessible AWS services** - most within free tier or costing just cents to complete. Each lab includes prerequisites, step-by-step requirements, hints, validation criteria, and cleanup instructions.

## Features

- **Quick Questions** - Multiple choice questions with instant feedback and explanations
- **Architect Scenarios** - Real-world situational problems with detailed solutions
- **Hands-on Labs** - Step-by-step AWS exercises with validation and cleanup instructions
- **AI Review (Optional)** - Type your own solution and get feedback from a principal cloud architect
- **Spaced Repetition** - Automatically prioritize questions you missed for better retention
- **Progress Tracking** - View your accuracy, mastery, and due items per topic
- **Mixed Mode** - Quiz across all topics or filter by exam/topic
- **Topic-based organization** - Study specific areas (VPC, IAM, Route 53, etc.)
- **Beautiful terminal UI** - Color-coded by exam type, panels, and styled text
- **Settings** - Persist your preferences (theme, AI, and model)

## Installation

```bash
cd aws_questions

# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

### Coverage Overview

Generate a quick summary of all topics and question counts:

```bash
python coverage.py
```

This writes `coverage.md` in the project root. Use `--stdout` to print instead.

### Settings

The app will create a `settings.json` file the first time you change preferences
in the Settings menu. It stores:

- Theme preference (dark/light)
- AI review enabled/disabled
- OpenAI model
- Optional OpenAI API key (see note below)

**Note:** Storing an API key in `settings.json` is optional. If set, the app will
use it; otherwise it will fall back to the `OPENAI_API_KEY` environment variable.

### AI Review (Optional)

To enable AI review for architect scenarios, set your OpenAI API key:

```bash
export OPENAI_API_KEY="your_key_here"
```

Optionally choose a model (default is `gpt-4o-mini`):

```bash
export OPENAI_MODEL="gpt-4o-mini"
```

You'll see:

```
┌─────────────────────────────────────────┐
│     AWS Certification Study CLI         │
│   Pro | Networking | Security Specialty │
└─────────────────────────────────────────┘

Select a topic:
[1]  VPC                 Networking
[2]  Route 53            Networking
[3]  IAM                 Security
[4]  KMS & Encryption    Security
[5]  Compute             Architect
[6]  Storage             Architect
[0]  Exit
```

## Project Structure

```
aws_questions/
├── main.py              # Entry point
├── quiz.py              # Quiz logic and question loading
├── ui.py                # Rich UI components
├── models.py            # Data classes
├── requirements.txt
└── questions/           # JSON data files
    ├── architect/       # Solutions Architect Professional
    ├── cloudops/        # CloudOps Engineer Associate (SOA-C03)
    ├── data_engineer/   # Data Engineer Associate (DEA-C01)
    ├── networking/      # Advanced Networking Specialty
    ├── security/        # Security Specialty
    └── data/            # Product deep dives (data services)
```

## Content Philosophy

To ensure this tool remains a valuable long-term resource, we follow a **Mixed Content Approach**. This balances foundational knowledge with advanced application and hands-on practice.

### 1. Product-Focused Questions (The "What")
- **Goal:** Maintain deep technical knowledge of specific services.
- **Content:** Deep dives into limits, specific features, and internal mechanics (e.g., "How does VPC Flow Log aggregation work?").
- **File Naming:** Use the product name (e.g., `vpc.json`, `iam.json`, `s3.json`).

### 2. Exam-Focused Scenarios (The "How")
- **Goal:** Master the art of architecture and problem-solving for Pro/Specialty exams.
- **Content:** Complex scenarios combining multiple services to solve business problems (e.g., "Designing for multi-region active-active disaster recovery").
- **File Naming:** Use the domain or strategy name (e.g., `disaster_recovery.json`, `hybrid_connectivity.json`).

### 3. Hands-on Labs (The "Do")
- **Goal:** Build muscle memory through real AWS console/CLI experience.
- **Content:** Step-by-step exercises that reinforce concepts by building actual infrastructure.
- **Design Principles:** Focus on affordable services (free tier or low cost), include cleanup instructions, provide validation criteria.

Future LLMs and contributors should maintain this balance. When adding new content, consider if it fills a technical "product gap," an architectural "scenario gap," or a hands-on "practice gap."

## Adding Your Own Questions

Create or edit JSON files in the `questions/` directory. Each file follows this format:

```json
{
  "topic": "Topic Name",
  "exam": "networking|security|architect|data_engineer|cloudops",
  "questions": [
    {
      "type": "quick",
      "question": "Your question here?",
      "options": ["Option A", "Option B", "Option C", "Option D"],
      "answer": 0,
      "explanation": "Why this answer is correct..."
    },
    {
      "type": "scenario",
      "situation": "A company needs to...",
      "requirements": ["Requirement 1", "Requirement 2"],
      "solution": "The recommended approach is...",
      "key_points": ["Key point 1", "Key point 2"]
    },
    {
      "type": "lab",
      "title": "Lab Title",
      "objective": "What you'll learn...",
      "difficulty": "beginner|intermediate|advanced",
      "estimated_time": "30-40 min",
      "services": ["S3", "Lambda"],
      "prerequisites": ["Prerequisite 1"],
      "requirements": ["Step 1", "Step 2", "Step 3"],
      "hints": ["Hint 1", "Hint 2"],
      "validation_criteria": ["Success criterion 1"],
      "solution_overview": "How it all fits together...",
      "cleanup": ["Delete resource 1", "Delete resource 2"]
    }
  ]
}
```

**Notes:**
- `answer` is a 0-based index (0 = first option)
- `exam` determines the color scheme (blue/red/orange/green/cyan)
- New JSON files are automatically discovered on startup
- Labs should include cleanup instructions to avoid unexpected AWS charges

## Color Scheme

| Exam Type | Color |
|-----------|-------|
| Architect | Orange |
| CloudOps | Cyan |
| Data Engineer | Green |
| Networking | Blue |
| Security | Red |

## Tips for Exam Prep

1. **Focus on weak areas** - Track which questions you miss and revisit those topics
2. **Understand the "why"** - Read explanations even for correct answers
3. **Practice scenarios** - The architect scenarios mirror real exam questions
4. **Do the labs** - Hands-on experience is invaluable for both exams and real-world skills
5. **Add your own questions** - Writing questions reinforces learning

## Question Sources for Contributors

When adding new questions, consider pulling from:

- **AWS Documentation** - Service FAQs, limits, and feature deep dives
- **AWS re:Invent Sessions** - Architecture patterns and best practices
- **AWS Well-Architected Framework** - The 6 pillars and design principles
- **AWS Whitepapers** - Security, networking, and migration guides
- **Practice Exam Patterns** - Question styles and scenario structures
- **Real-World Experience** - Actual problems you've solved

Good luck with your certifications!
