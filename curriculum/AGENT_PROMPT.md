# Agent Task: Create AWS Certification Content

## Instructions

You are creating content for an AWS certification study application.

**For Questions:**
1. Open `curriculum/TASK_CHECKLIST.md`
2. Pick any unchecked task (`[ ]`)
3. Create the questions as specified
4. Mark the task as complete (`[x]`)

**For Labs:**
1. Open `curriculum/LABS_CHECKLIST.md`
2. Pick any unchecked task (`[ ]`)
3. Create the labs as specified
4. Mark the task as complete (`[x]`)

## Project Structure

```
aws_questions/
├── questions/           # Where question files live
│   ├── networking/      # ANS-C01 topics
│   ├── security/        # SCS-C02 topics
│   ├── architect/       # SAP-C02 topics
│   ├── associate/       # SAA-C03 topics
│   ├── cloudops/        # SOA-C02 topics
│   └── data_engineer/   # DEA-C01 topics
├── curriculum/
│   ├── TASK_CHECKLIST.md    # Pick tasks from here
│   └── AGENT_PROMPT.md      # This file
└── scripts/
    └── coverage_analysis.py  # Verify your work
```

## Question File Format

Each file follows this structure:

```json
{
  "topic": "Topic Name",
  "category": "folder_name",
  "questions": [
    { ... question 1 ... },
    { ... question 2 ... }
  ]
}
```

## Quick Question Format

```json
{
  "type": "quick",
  "question": "What is the question?",
  "options": ["Option A", "Option B", "Option C", "Option D"],
  "answer": 0,
  "explanation": "Why A is correct. Why B/C/D are wrong.",
  "tags": {
    "exams": ["EXAM-CODE"],
    "services": ["Service Name"],
    "domains": {
      "EXAM-CODE": "domain_X"
    }
  }
}
```

**Notes:**
- `answer` is 0-indexed (0=first option, 1=second, etc.)
- Always 4 options
- Explanation should teach, not just state the answer

## Scenario Question Format

```json
{
  "type": "scenario",
  "situation": "A company needs to [business context with constraints]...",
  "requirements": [
    "Technical requirement 1",
    "Business requirement 2",
    "Constraint 3"
  ],
  "solution": "Use [Service] configured with [details]. This works because...",
  "key_points": [
    "Why this solution fits",
    "Why alternatives don't work",
    "Important consideration"
  ],
  "tags": {
    "exams": ["EXAM-CODE"],
    "services": ["Service1", "Service2"],
    "domains": {
      "EXAM-CODE": "domain_X"
    }
  }
}
```

## Exam Codes Reference

| Code | Exam Name | Question Folder |
|------|-----------|-----------------|
| ANS-C01 | Advanced Networking Specialty | networking/ |
| SCS-C02 | Security Specialty | security/ |
| SAP-C02 | Solutions Architect Professional | architect/ |
| SAA-C03 | Solutions Architect Associate | associate/ |
| SOA-C02 | SysOps Administrator Associate | cloudops/ |
| DEA-C01 | Data Engineer Associate | data_engineer/ |

## Domain Reference

Check `curriculum/MISSING_QUESTIONS_PLAN.md` for domain details per exam.

Quick reference:
- `domain_1`, `domain_2`, etc. map to exam blueprint sections
- Each task in the checklist specifies which domain it belongs to

## Lab File Format

Each labs.json file follows this structure:

```json
{
  "domain": "Domain Name",
  "domain_id": "domain_X",
  "exam": "EXAM-CODE",
  "labs": [
    { ... lab 1 ... },
    { ... lab 2 ... }
  ]
}
```

### Lab Entry Format

```json
{
  "id": "lab-unique-id",
  "title": "Lab Title",
  "description": "What this lab teaches and why it matters.",
  "difficulty": "beginner|intermediate|advanced",
  "duration": "30-45 minutes",
  "services": ["Service1", "Service2"],
  "objectives": [
    "Learn to configure X",
    "Understand how Y works",
    "Practice troubleshooting Z"
  ],
  "checklist": [
    "Step 1: Create the VPC",
    "Step 2: Configure subnets",
    "Step 3: Set up routing",
    "Step 4: Test connectivity"
  ],
  "watch_out_for": [
    "Remember to enable DNS hostnames on the VPC",
    "Security group rules are stateful, NACLs are not",
    "Check route table associations"
  ],
  "cleanup": [
    "Delete EC2 instances first",
    "Remove NAT Gateway (costs money)",
    "Delete VPC and all dependencies"
  ],
  "iac_prompt": "Create Terraform code for a VPC with public and private subnets across 2 AZs, including NAT Gateway, Internet Gateway, and appropriate route tables."
}
```

**Field notes:**
- `difficulty`: beginner (follow along), intermediate (some decisions), advanced (design choices)
- `duration`: realistic time estimate including reading
- `checklist`: high-level steps, not click-by-click instructions
- `watch_out_for`: common mistakes and gotchas
- `cleanup`: order matters to avoid dependency errors
- `iac_prompt`: prompt for AI to generate Terraform/CloudFormation

---

## Quality Guidelines

### Good Questions
- Test decision-making and understanding
- Include realistic constraints
- Have plausible wrong answers
- Explain why wrong answers are wrong

### Bad Questions
- Pure memorization/trivia
- "Which service does X?" with obvious answer
- Trick questions or gotchas
- Questions with "always" or "never"

### Difficulty Mix
- 40% foundational (know the service basics)
- 40% intermediate (know when/how to use it)
- 20% advanced (edge cases, limits, integration)

## Validation

After creating content:

```bash
# Verify JSON is valid (questions)
python -m json.tool questions/[folder]/[file].json > /dev/null

# Verify JSON is valid (labs)
python -m json.tool curriculum/[EXAM-CODE]/[domain]/labs.json > /dev/null

# Check coverage improvement
.venv/bin/python scripts/coverage_analysis.py --exam [EXAM-CODE]
```

## Example Reference

See `questions/networking/vpc.json` for a complete example with both quick and scenario questions.

## When You're Done

1. Validate the JSON loads correctly
2. Mark the task as `[x]` in the appropriate checklist:
   - Questions: `curriculum/TASK_CHECKLIST.md`
   - Labs: `curriculum/LABS_CHECKLIST.md`
3. Update the progress summary in that checklist
4. Commit your changes
