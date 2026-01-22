"""Progress tracking and spaced repetition for AWS Study CLI."""

from __future__ import annotations

import hashlib
import json
import random
from dataclasses import asdict, dataclass
from datetime import datetime, timedelta
from pathlib import Path


PROGRESS_FILE = Path(__file__).parent.parent / "progress.json"

# Spaced repetition intervals (in days) based on consecutive correct answers
# 0 correct = immediate, 1 = 1 day, 2 = 3 days, 3 = 7 days, 4 = 14 days, 5+ = 30 days
INTERVALS = [0, 1, 3, 7, 14, 30]


@dataclass
class QuestionProgress:
    """Progress data for a single question."""
    question_id: str
    topic: str
    question_type: str  # 'quick' or 'scenario'
    consecutive_correct: int = 0
    total_attempts: int = 0
    total_correct: int = 0
    last_answered: str | None = None  # ISO format
    next_review: str | None = None  # ISO format
    
    def record_answer(self, correct: bool) -> None:
        """Record an answer and update spaced repetition schedule."""
        self.total_attempts += 1
        now = datetime.now()
        self.last_answered = now.isoformat()
        
        if correct:
            self.total_correct += 1
            self.consecutive_correct += 1
        else:
            self.consecutive_correct = 0
        
        # Calculate next review date
        interval_index = min(self.consecutive_correct, len(INTERVALS) - 1)
        interval_days = INTERVALS[interval_index]
        self.next_review = (now + timedelta(days=interval_days)).isoformat()
    
    def is_due(self) -> bool:
        """Check if this question is due for review."""
        if self.next_review is None:
            return True  # Never answered
        return datetime.now() >= datetime.fromisoformat(self.next_review)
    
    def days_until_review(self) -> int:
        """Days until next review (negative if overdue)."""
        if self.next_review is None:
            return -999  # Very overdue
        delta = datetime.fromisoformat(self.next_review) - datetime.now()
        return delta.days
    
    def accuracy(self) -> float:
        """Return accuracy as a percentage."""
        if self.total_attempts == 0:
            return 0.0
        return (self.total_correct / self.total_attempts) * 100


class ProgressTracker:
    """Manages progress data for all questions."""
    
    def __init__(self, file_path: Path = PROGRESS_FILE) -> None:
        self.file_path: Path = file_path
        self.progress: dict[str, QuestionProgress] = {}
        self.load()
    
    def load(self) -> None:
        """Load progress from disk."""
        if self.file_path.exists():
            try:
                with open(self.file_path, "r") as f:
                    data = json.load(f)
                for qid, qdata in data.items():
                    self.progress[qid] = QuestionProgress(**qdata)
            except (json.JSONDecodeError, TypeError):
                self.progress = {}
    
    def save(self) -> None:
        """Save progress to disk."""
        data = {qid: asdict(qp) for qid, qp in self.progress.items()}
        with open(self.file_path, "w") as f:
            json.dump(data, f, indent=2)
    
    def get_or_create(self, question_id: str, topic: str, question_type: str) -> QuestionProgress:
        """Get existing progress or create new entry."""
        if question_id not in self.progress:
            self.progress[question_id] = QuestionProgress(
                question_id=question_id,
                topic=topic,
                question_type=question_type
            )
        return self.progress[question_id]
    
    def record_answer(self, question_id: str, topic: str, question_type: str, correct: bool) -> None:
        """Record an answer for a question."""
        progress = self.get_or_create(question_id, topic, question_type)
        progress.record_answer(correct)
        self.save()
    
    def get_due_questions(self, question_ids: list[str]) -> list[str]:
        """Get question IDs that are due for review, sorted by priority.
        
        Questions with equal priority (same days_until_review) are randomized.
        """
        due: list[tuple[str, int]] = []
        for qid in question_ids:
            if qid in self.progress:
                if self.progress[qid].is_due():
                    due.append((qid, self.progress[qid].days_until_review()))
            else:
                # Never answered = highest priority
                due.append((qid, -999))
        
        # Shuffle first so questions with equal priority are randomized
        # (Python's sort is stable, so shuffling before sorting randomizes within groups)
        random.shuffle(due)
        
        # Sort by days until review (most overdue first)
        due.sort(key=lambda x: x[1])
        return [qid for qid, _ in due]
    
    def get_stats(self) -> dict[str, int | float]:
        """Get overall progress statistics."""
        if not self.progress:
            return {
                "total_questions": 0,
                "questions_attempted": 0,
                "total_attempts": 0,
                "total_correct": 0,
                "accuracy": 0.0,
                "due_count": 0,
                "mastered_count": 0
            }
        
        total_attempts = sum(p.total_attempts for p in self.progress.values())
        total_correct = sum(p.total_correct for p in self.progress.values())
        due_count = sum(1 for p in self.progress.values() if p.is_due())
        # "Mastered" = 3+ consecutive correct
        mastered_count = sum(1 for p in self.progress.values() if p.consecutive_correct >= 3)
        
        return {
            "total_questions": len(self.progress),
            "questions_attempted": sum(1 for p in self.progress.values() if p.total_attempts > 0),
            "total_attempts": total_attempts,
            "total_correct": total_correct,
            "accuracy": (total_correct / total_attempts * 100) if total_attempts > 0 else 0.0,
            "due_count": due_count,
            "mastered_count": mastered_count
        }
    
    def get_topic_stats(self) -> dict[str, dict[str, int]]:
        """Get progress statistics grouped by topic."""
        topics: dict[str, dict[str, int]] = {}
        
        for p in self.progress.values():
            if p.topic not in topics:
                topics[p.topic] = {
                    "attempts": 0,
                    "correct": 0,
                    "due": 0,
                    "mastered": 0
                }
            topics[p.topic]["attempts"] += p.total_attempts
            topics[p.topic]["correct"] += p.total_correct
            if p.is_due():
                topics[p.topic]["due"] += 1
            if p.consecutive_correct >= 3:
                topics[p.topic]["mastered"] += 1
        
        return topics


def generate_question_id(question_text: str, topic: str) -> str:
    """Generate a stable ID for a question based on its content."""
    content = f"{topic}:{question_text}"
    return hashlib.md5(content.encode()).hexdigest()[:12]
