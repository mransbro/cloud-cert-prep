"""Quiz logic and question loading for AWS Study CLI."""

from __future__ import annotations

import json
import random
from pathlib import Path

from models import ArchitectScenario, Lab, QuickQuestion, TopicData
from ui import (
    console,
    display_question,
    show_result,
    display_scenario_intro,
    prompt_scenario_response,
    display_scenario_solution,
    display_ai_review,
    show_quiz_summary,
    show_scenarios_complete,
    show_labs_complete,
    show_no_questions,
    show_loading,
    prompt_self_rating,
    clear_screen,
    display_lab,
    prompt_lab_complete
)
from ai_review import review_architect_answer
from settings import Settings
from progress import ProgressTracker, generate_question_id


QUESTIONS_DIR = Path(__file__).parent.parent / "questions"


# (display_name, exam_type, file_path, quick_count, scenario_count, lab_count)
TopicInfo = tuple[str, str, str, int, int, int]


def discover_topics() -> list[TopicInfo]:
    """
    Discover all available topic files.
    
    Returns:
        List of (display_name, exam_type, file_path, quick_count, scenario_count, lab_count) tuples
    """
    topics: list[TopicInfo] = []
    
    for exam_dir in QUESTIONS_DIR.iterdir():
        if exam_dir.is_dir():
            exam_type = exam_dir.name
            for json_file in exam_dir.glob("*.json"):
                try:
                    with open(json_file, "r") as f:
                        data = json.load(f)
                    display_name = data.get("topic", json_file.stem.title())
                    questions = data.get("questions", [])
                    quick_count = sum(1 for q in questions if q.get("type") == "quick")
                    scenario_count = sum(1 for q in questions if q.get("type") == "scenario")
                    lab_count = sum(1 for q in questions if q.get("type") == "lab")
                    topics.append((display_name, exam_type, str(json_file), quick_count, scenario_count, lab_count))
                except (json.JSONDecodeError, KeyError):
                    continue
    
    # Sort by exam type, then by topic name
    topics.sort(key=lambda x: (x[1], x[0]))
    return topics


def load_topic(file_path: str) -> TopicData | None:
    """Load a topic from a JSON file."""
    try:
        with open(file_path, "r") as f:
            data = json.load(f)
        return TopicData.from_dict(data)
    except (json.JSONDecodeError, FileNotFoundError, KeyError) as e:
        console.print(f"[red]Error loading topic: {e}[/red]")
        return None


def load_multiple_topics(file_paths: list[str]) -> list[TopicData]:
    """Load multiple topic files."""
    topics = []
    for path in file_paths:
        topic = load_topic(path)
        if topic:
            topics.append(topic)
    return topics


def merge_topics(topics: list[TopicData], label: str = "Mixed") -> TopicData:
    """Merge multiple topics into a single TopicData for mixed quizzes."""
    all_quick: list[QuickQuestion] = []
    all_scenarios: list[ArchitectScenario] = []
    all_labs: list[Lab] = []
    exam_types: set[str] = set()
    
    for topic in topics:
        all_quick.extend(topic.quick_questions)
        all_scenarios.extend(topic.scenarios)
        all_labs.extend(topic.labs)
        exam_types.add(topic.exam)
    
    # Pick a representative exam type for coloring (or 'mixed')
    exam = list(exam_types)[0] if len(exam_types) == 1 else "mixed"
    
    return TopicData(
        topic=label,
        exam=exam,
        quick_questions=all_quick,
        scenarios=all_scenarios,
        labs=all_labs
    )


def run_quick_quiz(
    topic: TopicData,
    shuffle: bool = True,
    use_spaced_repetition: bool = True
) -> None:
    """Run a quick questions quiz session."""
    questions = topic.quick_questions.copy()
    
    if not questions:
        show_no_questions("quick")
        return
    
    tracker = ProgressTracker()
    
    # Generate IDs and pair with questions
    questions_with_ids = [
        (q, generate_question_id(q.question, topic.topic))
        for q in questions
    ]
    
    if use_spaced_repetition:
        # Sort by spaced repetition priority (due questions first, randomized within equal priority)
        all_ids = [qid for _, qid in questions_with_ids]
        due_order = tracker.get_due_questions(all_ids)
        id_to_priority = {qid: i for i, qid in enumerate(due_order)}
        questions_with_ids.sort(key=lambda x: id_to_priority.get(x[1], 999))
        show_loading("Prioritizing by spaced repetition...", 0.25)
    elif shuffle:
        random.shuffle(questions_with_ids)
        show_loading("Shuffling questions...", 0.25)
    
    correct = 0
    total = len(questions_with_ids)
    
    for i, (question, qid) in enumerate(questions_with_ids, 1):
        clear_screen()
        show_loading("Loading question...", 0.12)
        user_answer = display_question(question, i, total, topic.exam)
        if user_answer is None:
            console.print("[yellow]Skipped.[/yellow]\n")
            continue
        
        is_correct = question.is_correct(user_answer)
        if is_correct:
            correct += 1
        
        # Record for spaced repetition
        tracker.record_answer(qid, topic.topic, "quick", is_correct)
        
        show_result(question, user_answer, topic.exam)
    
    show_quiz_summary(correct, total, topic.exam)


def run_scenarios(
    topic: TopicData,
    shuffle: bool = True,
    settings: Settings | None = None,
    use_spaced_repetition: bool = True
) -> None:
    """Run an architect scenarios session."""
    scenarios = topic.scenarios.copy()
    
    if not scenarios:
        show_no_questions("scenario")
        return
    
    tracker = ProgressTracker()
    
    # Generate IDs and pair with scenarios
    scenarios_with_ids = [
        (s, generate_question_id(s.situation, topic.topic))
        for s in scenarios
    ]
    
    if use_spaced_repetition:
        # Sort by spaced repetition priority (due scenarios first, randomized within equal priority)
        all_ids = [sid for _, sid in scenarios_with_ids]
        due_order = tracker.get_due_questions(all_ids)
        id_to_priority = {sid: i for i, sid in enumerate(due_order)}
        scenarios_with_ids.sort(key=lambda x: id_to_priority.get(x[1], 999))
        show_loading("Prioritizing by spaced repetition...", 0.25)
    elif shuffle:
        random.shuffle(scenarios_with_ids)
        show_loading("Preparing scenarios...", 0.25)
    
    total = len(scenarios_with_ids)
    
    for i, (scenario, sid) in enumerate(scenarios_with_ids, 1):
        clear_screen()
        show_loading("Loading scenario...", 0.12)
        display_scenario_intro(scenario, i, total, topic.exam)

        review_text = review_model = review_error = None
        user_answer = ""
        ai_enabled = settings.ai_enabled if settings else False

        if ai_enabled:
            user_answer = prompt_scenario_response()
            if user_answer:
                show_loading("Reviewing with AI...", 0.35)
                review_text, review_model, review_error = review_architect_answer(
                    scenario,
                    user_answer,
                    model=settings.ai_model,
                    api_key=settings.ai_api_key or None
                )

        reveal = console.input(
            "\n[yellow]Press Enter (or type 'r') to reveal, 'q' to quit[/yellow] "
        ).strip().lower()
        if reveal == "q":
            raise KeyboardInterrupt

        display_scenario_solution(scenario)

        if review_text:
            display_ai_review(review_text, review_model or "model")
        elif review_error:
            console.print(f"[yellow]{review_error}[/yellow]\n")

        # Self-rating for spaced repetition
        rating = prompt_self_rating()
        if rating is not None:
            # 3 = correct (nailed it), 1-2 = incorrect (needs review)
            tracker.record_answer(sid, topic.topic, "scenario", rating == 3)
        
        console.input("[dim]Press Enter to continue[/dim]")
    
    show_scenarios_complete(total, topic.exam)


def run_labs(
    topic: TopicData,
    shuffle: bool = True,
    use_spaced_repetition: bool = True
) -> None:
    """Run a hands-on labs session."""
    labs = topic.labs.copy()
    
    if not labs:
        show_no_questions("lab")
        return
    
    tracker = ProgressTracker()
    
    # Generate IDs and pair with labs
    labs_with_ids: list[tuple[Lab, str]] = [
        (lab, generate_question_id(lab.title, topic.topic))
        for lab in labs
    ]
    
    if use_spaced_repetition:
        # Sort by spaced repetition priority (due labs first, randomized within equal priority)
        all_ids = [lid for _, lid in labs_with_ids]
        due_order = tracker.get_due_questions(all_ids)
        id_to_priority = {lid: i for i, lid in enumerate(due_order)}
        labs_with_ids.sort(key=lambda x: id_to_priority.get(x[1], 999))
        show_loading("Prioritizing by spaced repetition...", 0.25)
    elif shuffle:
        random.shuffle(labs_with_ids)
        show_loading("Preparing labs...", 0.25)
    
    total = len(labs_with_ids)
    completed = 0
    
    for i, (lab, lid) in enumerate(labs_with_ids, 1):
        clear_screen()
        show_loading("Loading lab...", 0.12)
        
        # Display the lab and wait for user to work through it
        action = display_lab(lab, i, total, topic.exam)
        
        if action == "quit":
            raise KeyboardInterrupt
        
        # Ask if they completed it
        is_complete = prompt_lab_complete()
        
        if is_complete:
            completed += 1
            tracker.record_answer(lid, topic.topic, "lab", True)
        else:
            tracker.record_answer(lid, topic.topic, "lab", False)
        
        console.input("\n[dim]Press Enter to continue[/dim]")
    
    show_labs_complete(completed, total, topic.exam)
