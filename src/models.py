"""Data models for AWS Study CLI questions and scenarios."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


# AWS Certification Exam Codes
class ExamCode:
    """Constants for AWS certification exam codes."""
    ANS_C01 = "ANS-C01"  # Advanced Networking Specialty
    SCS_C02 = "SCS-C02"  # Security Specialty
    SAP_C02 = "SAP-C02"  # Solutions Architect Professional
    DEA_C01 = "DEA-C01"  # Data Engineer Associate
    SOA_C02 = "SOA-C02"  # SysOps Administrator Associate
    SAA_C03 = "SAA-C03"  # Solutions Architect Associate
    DOP_C02 = "DOP-C02"  # DevOps Engineer Professional
    DVA_C02 = "DVA-C02"  # Developer Associate
    MLS_C01 = "MLS-C01"  # Machine Learning Specialty
    DBS_C01 = "DBS-C01"  # Database Specialty


@dataclass
class QuestionTags:
    """Tags for categorizing questions across exams and services."""
    exams: list[str] = field(default_factory=list)  # e.g., ["ANS-C01", "SAP-C02"]
    services: list[str] = field(default_factory=list)  # e.g., ["VPC", "Transit Gateway"]
    domains: dict[str, str] = field(default_factory=dict)  # e.g., {"ANS-C01": "domain_1"}
    
    @classmethod
    def from_dict(cls, data: dict | None) -> "QuestionTags":
        """Create QuestionTags from a dictionary."""
        if data is None:
            return cls()
        return cls(
            exams=data.get("exams", []),
            services=data.get("services", []),
            domains=data.get("domains", {})
        )
    
    def matches_exam(self, exam_code: str) -> bool:
        """Check if this question is tagged for a specific exam."""
        return not self.exams or exam_code in self.exams
    
    def matches_service(self, service: str) -> bool:
        """Check if this question is tagged for a specific service."""
        return not self.services or service in self.services
    
    def get_domain_for_exam(self, exam_code: str) -> str | None:
        """Get the domain this question belongs to for a specific exam."""
        return self.domains.get(exam_code)


@dataclass
class QuickQuestion:
    """A multiple choice question for quick review."""
    question: str
    options: list[str]
    answer: int  # Index of correct answer (0-based)
    explanation: str
    tags: QuestionTags = field(default_factory=QuestionTags)
    
    def is_correct(self, user_answer: int) -> bool:
        """Check if the user's answer is correct."""
        return user_answer == self.answer
    
    def get_correct_answer(self) -> str:
        """Get the text of the correct answer."""
        return self.options[self.answer]


@dataclass
class ArchitectScenario:
    """An architect scenario with requirements and solution."""
    situation: str
    requirements: list[str]
    solution: str
    key_points: list[str]
    tags: QuestionTags = field(default_factory=QuestionTags)


@dataclass
class Lab:
    """A hands-on lab exercise to build in AWS."""
    title: str
    objective: str
    difficulty: str  # "beginner", "intermediate", "advanced"
    estimated_time: str  # e.g., "30-45 min"
    services: list[str]  # AWS services used
    prerequisites: list[str]  # What's needed before starting
    requirements: list[str]  # What to build/achieve
    hints: list[str]  # Help if stuck (all shown at once)
    validation_criteria: list[str]  # How to verify success
    solution_overview: str  # High-level solution approach
    cleanup: list[str]  # Steps to teardown and avoid charges
    tags: QuestionTags = field(default_factory=QuestionTags)


@dataclass
class TopicData:
    """Container for all questions in a topic file."""
    topic: str
    exam: str  # Legacy field for backwards compatibility
    quick_questions: list[QuickQuestion]
    scenarios: list[ArchitectScenario]
    labs: list[Lab] = field(default_factory=list)
    
    @classmethod
    def from_dict(cls, data: dict) -> "TopicData":
        """Create TopicData from a dictionary (loaded from JSON)."""
        quick_questions: list[QuickQuestion] = []
        scenarios: list[ArchitectScenario] = []
        labs: list[Lab] = []
        
        # File-level defaults for tags (can be overridden per question)
        file_exam = data.get("exam", "")
        file_services = data.get("services", [])
        
        for q in data.get("questions", []):
            # Parse tags, with file-level defaults
            tags_data = q.get("tags", {})
            if not tags_data.get("exams") and file_exam:
                # Infer exam from file if not specified
                tags_data["exams"] = tags_data.get("exams", [])
            if not tags_data.get("services") and file_services:
                tags_data["services"] = file_services
            
            tags = QuestionTags.from_dict(tags_data if tags_data else None)
            
            if q.get("type") == "quick":
                quick_questions.append(QuickQuestion(
                    question=q["question"],
                    options=q["options"],
                    answer=q["answer"],
                    explanation=q["explanation"],
                    tags=tags
                ))
            elif q.get("type") == "scenario":
                scenarios.append(ArchitectScenario(
                    situation=q["situation"],
                    requirements=q["requirements"],
                    solution=q["solution"],
                    key_points=q["key_points"],
                    tags=tags
                ))
            elif q.get("type") == "lab":
                labs.append(Lab(
                    title=q["title"],
                    objective=q["objective"],
                    difficulty=q.get("difficulty", "intermediate"),
                    estimated_time=q.get("estimated_time", "30-60 min"),
                    services=q.get("services", []),
                    prerequisites=q.get("prerequisites", []),
                    requirements=q["requirements"],
                    hints=q.get("hints", []),
                    validation_criteria=q.get("validation_criteria", []),
                    solution_overview=q.get("solution_overview", ""),
                    cleanup=q.get("cleanup", []),
                    tags=tags
                ))
        
        return cls(
            topic=data["topic"],
            exam=data.get("exam", ""),
            quick_questions=quick_questions,
            scenarios=scenarios,
            labs=labs
        )
    
    def filter_by_exam(self, exam_code: str) -> "TopicData":
        """Return a new TopicData with only questions matching the exam."""
        return TopicData(
            topic=self.topic,
            exam=self.exam,
            quick_questions=[q for q in self.quick_questions if q.tags.matches_exam(exam_code)],
            scenarios=[s for s in self.scenarios if s.tags.matches_exam(exam_code)],
            labs=[lab for lab in self.labs if lab.tags.matches_exam(exam_code)]
        )
    
    def filter_by_service(self, service: str) -> "TopicData":
        """Return a new TopicData with only questions matching the service."""
        return TopicData(
            topic=self.topic,
            exam=self.exam,
            quick_questions=[q for q in self.quick_questions if q.tags.matches_service(service)],
            scenarios=[s for s in self.scenarios if s.tags.matches_service(service)],
            labs=[lab for lab in self.labs if lab.tags.matches_service(service)]
        )


# Color scheme for different exam types
EXAM_COLORS = {
    "networking": "blue",
    "security": "red",
    "architect": "orange1",
    "data": "green",
    "data_engineer": "green",
    "cloudops": "cyan",
    "associate": "yellow",
    "mixed": "magenta"
}

# Exam display names (code + name)
EXAM_NAMES = {
    "networking": "ANS-C01 Advanced Networking",
    "security": "SCS-C02 Security Specialty",
    "architect": "SAP-C02 Solutions Architect Pro",
    "data_engineer": "DEA-C01 Data Engineer",
    "cloudops": "SOA-C02 SysOps Administrator",
    "associate": "SAA-C03 Solutions Architect Assoc",
    "data": "General Data Services (S3/RDS/DDB)",
    "mixed": "All Exams Mixed"
}


def get_exam_color(exam_key: str) -> str:
    """Get the color for an exam key."""
    return EXAM_COLORS.get(exam_key, "white")


def get_exam_display_name(exam_key: str) -> str:
    """Get the display name for an exam key."""
    return EXAM_NAMES.get(exam_key, exam_key.replace("_", " ").title())
