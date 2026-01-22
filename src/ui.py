"""Rich UI components for AWS Study CLI."""

from __future__ import annotations

import time

from rich import box
from rich.align import Align
from rich.columns import Columns
from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.prompt import IntPrompt, Prompt
from rich.rule import Rule
from rich.table import Table
from rich.text import Text

from ai_review import test_openai_key
from models import EXAM_COLORS, ArchitectScenario, Lab, QuickQuestion, get_exam_display_name
from progress import ProgressTracker
from settings import Settings

console: Console = Console()

THEMES: dict[str, dict[str, str]] = {
    "dark": {
        "accent": "bright_cyan",
        "header": "bold magenta",
        "muted": "dim",
        "logo": "yellow"
    },
    "light": {
        "accent": "blue",
        "header": "bold purple",
        "muted": "grey50",
        "logo": "dark_orange"
    }
}

CURRENT_THEME: str = "dark"


def set_theme(theme: str) -> None:
    """Set the active theme for UI accents."""
    global CURRENT_THEME
    if theme in THEMES:
        CURRENT_THEME = theme


def _theme_value(key: str, default: str) -> str:
    """Get a theme value with fallback."""
    return THEMES.get(CURRENT_THEME, THEMES["dark"]).get(key, default)


def _progress_bar(current: int, total: int, width: int = 24, color: str = "green") -> Text:
    """Render a simple ASCII progress bar."""
    if total <= 0:
        total = 1
    ratio = current / total
    filled = max(0, min(width, int(ratio * width)))
    bar = Text()
    bar.append("Progress ", style="dim")
    bar.append(f"{current}/{total} ", style="bold")
    bar.append("[", style="dim")
    bar.append("=" * filled, style=color)
    bar.append("-" * (width - filled), style="dim")
    bar.append("]", style="dim")
    return bar


def show_loading(message: str, duration: float = 0.2) -> None:
    """Display a brief loading spinner for polish."""
    with console.status(f"[{_theme_value('accent', 'bright_cyan')}] {message}[/]", spinner="dots"):
        time.sleep(duration)


def display_banner() -> None:
    """Display the welcome banner."""
    logo = Text()
    logo.append("   _        _   _\n", style=_theme_value("logo", "yellow"))
    logo.append("  /_\\  _ __| |_| |\n", style=_theme_value("logo", "yellow"))
    logo.append(" / _ \\| '_ \\  _| |\n", style=_theme_value("logo", "yellow"))
    logo.append("/_/ \\_\\ .__/\\__|_|\n", style=_theme_value("logo", "yellow"))
    logo.append("      |_|", style=_theme_value("logo", "yellow"))

    title = Text()
    title.append("AWS Study CLI\n", style="bold white")
    title.append("Mixed Focus: Products + Scenarios", style=_theme_value("muted", "dim"))

    exams = Text()
    exams.append("SAP-C02", style="bold orange1")
    exams.append("  •  ", style=_theme_value("muted", "dim"))
    exams.append("ANS-C01", style="bold blue")
    exams.append("  •  ", style=_theme_value("muted", "dim"))
    exams.append("SCS-C02", style="bold red")
    exams.append("  •  ", style=_theme_value("muted", "dim"))
    exams.append("DEA-C01", style="bold green")
    exams.append("  •  ", style=_theme_value("muted", "dim"))
    exams.append("SOA-C02", style="bold cyan")

    content = Columns(
        [Align.left(logo), Align.center(title), Align.center(exams)],
        equal=True,
        expand=True
    )

    panel = Panel(
        content,
        border_style=_theme_value("accent", "bright_cyan"),
        box=box.ROUNDED,
        padding=(1, 2)
    )
    console.print()
    console.print(panel)
    console.print()


# (display_name, exam_type, file_path, quick_count, scenario_count, lab_count)
TopicInfo = tuple[str, str, str, int, int, int]


def topic_menu(topics: list[TopicInfo]) -> tuple[str, str] | None:
    """
    Display topic selection menu.
    
    Args:
        topics: List of (display_name, exam_type, file_path, quick_count, scenario_count, lab_count) tuples
    
    Returns:
        Selected (exam_type, file_path) or None if cancelled
    """
    console.print(f"[{_theme_value('accent', 'bright_cyan')}]Select a topic[/]\n")
    
    table = Table(
        show_header=True,
        header_style=_theme_value("header", "bold magenta"),
        box=box.SIMPLE_HEAVY,
        padding=(0, 2)
    )
    table.add_column("#", style="dim", width=4, justify="right")
    table.add_column("Topic", style="bold")
    table.add_column("Exam", style="italic")
    table.add_column("Q/S/L", style="dim", justify="right")
    
    for i, (name, exam, _, quick_count, scenario_count, lab_count) in enumerate(topics, 1):
        color = EXAM_COLORS.get(exam, "white")
        table.add_row(
            f"[{i}]",
            name,
            f"[{color}]{get_exam_display_name(exam)}[/{color}]",
            f"{quick_count}/{scenario_count}/{lab_count}"
        )
    
    table.add_row(f"[0]", f"[{_theme_value('muted', 'dim')}]Exit[/]", "")

    panel = Panel(
        table,
        title=f"[{_theme_value('accent', 'bright_cyan')}]Topics[/]",
        border_style=_theme_value("accent", "bright_cyan"),
        box=box.ROUNDED,
        padding=(1, 1)
    )
    console.print(panel)
    console.print()
    
    choice = IntPrompt.ask(
        "[cyan]Enter your choice[/cyan]",
        default=0
    )
    
    if choice == 0 or choice > len(topics):
        return None
    
    _, exam, path, _, _, _ = topics[choice - 1]
    return (exam, path)


def mode_menu() -> str | None:
    """
    Display mode selection menu.
    
    Returns:
        'quick', 'scenario', 'lab', or None if cancelled
    """
    console.print(f"\n[{_theme_value('accent', 'bright_cyan')}]Select mode[/]\n")
    
    table = Table(
        show_header=True,
        header_style=_theme_value("header", "bold magenta"),
        box=box.SIMPLE_HEAVY,
        padding=(0, 2)
    )
    table.add_column("#", style="dim", width=4, justify="right")
    table.add_column("Mode", style="bold")
    table.add_column("Description")
    
    table.add_row("[1]", "Quick Questions", "[dim]Multiple choice review[/dim]")
    table.add_row("[2]", "Architect Scenarios", "[dim]Situational problems[/dim]")
    table.add_row("[3]", "Hands-on Labs", "[dim]Build it in your AWS account[/dim]")
    table.add_row("[0]", f"[{_theme_value('muted', 'dim')}]Back[/]", "")
    
    panel = Panel(
        table,
        title=f"[{_theme_value('accent', 'bright_cyan')}]Modes[/]",
        border_style=_theme_value("accent", "bright_cyan"),
        box=box.ROUNDED,
        padding=(1, 1)
    )
    console.print(panel)
    console.print()
    
    choice = IntPrompt.ask(
        "[cyan]Enter your choice[/cyan]",
        default=0
    )
    
    if choice == 1:
        return "quick"
    elif choice == 2:
        return "scenario"
    elif choice == 3:
        return "lab"
    return None


def display_question(
    question: QuickQuestion,
    question_num: int,
    total: int,
    exam_type: str
) -> int | None:
    """
    Display a quick question and get user's answer.
    
    Returns:
        User's answer (0-based index)
    """
    color = EXAM_COLORS.get(exam_type, "white")
    
    console.print(Align.center(_progress_bar(question_num, total, color=color)))
    console.print()

    # Question panel
    header = f"Question {question_num} of {total}"
    question_panel = Panel(
        Text(question.question, style="bold"),
        title=f"[{color}]{header}[/{color}]",
        border_style=color,
        box=box.ROUNDED,
        padding=(1, 2)
    )
    console.print()
    console.print(question_panel)
    
    # Options table
    console.print()
    for i, option in enumerate(question.options):
        letter = chr(65 + i)  # A, B, C, D...
        console.print(f"  [{color}]{letter}[/{color}]  {option}")
    console.print()
    
    # Get answer
    valid_letters = [chr(65 + i) for i in range(len(question.options))]
    shortcut_hint = "/".join(valid_letters + ["N", "Q"])
    while True:
        answer = Prompt.ask(
            f"[cyan]Your answer ({shortcut_hint})[/cyan]"
        ).upper().strip()
        
        if answer == "Q":
            raise KeyboardInterrupt
        if answer == "N":
            return None
        if answer in valid_letters:
            return valid_letters.index(answer)
        console.print(f"[red]Please enter one of: {', '.join(valid_letters)}[/red]")


def show_result(
    question: QuickQuestion,
    user_answer: int,
    exam_type: str
) -> None:
    """Display the result of a question with explanation."""
    color = EXAM_COLORS.get(exam_type, "white")
    correct = question.is_correct(user_answer)
    
    if correct:
        result_text = Text("✓ Correct!", style="bold green")
    else:
        result_text = Text()
        result_text.append("✗ Incorrect. ", style="bold red")
        result_text.append(f"The answer is: ", style="white")
        result_text.append(question.get_correct_answer(), style="bold green")
    
    console.print()
    console.print(result_text)
    console.print(Rule(style="dim"))
    
    # Explanation panel
    explanation_panel = Panel(
        Markdown(question.explanation),
        title="[yellow]Explanation[/yellow]",
        border_style="yellow",
        box=box.ROUNDED,
        padding=(0, 2)
    )
    console.print(explanation_panel)
    console.print()
    
    Prompt.ask("[dim]Press Enter to continue[/dim]")


def display_scenario_intro(
    scenario: ArchitectScenario,
    scenario_num: int,
    total: int,
    exam_type: str
) -> None:
    """Display scenario setup (situation + requirements)."""
    color = EXAM_COLORS.get(exam_type, "white")
    
    console.print()
    console.print(Align.center(_progress_bar(scenario_num, total, color=color)))
    console.print(Rule(f"[{color}]Scenario {scenario_num} of {total}[/{color}]"))
    console.print()
    
    situation_panel = Panel(
        Markdown(scenario.situation),
        title="[bold]Situation[/bold]",
        border_style=color,
        box=box.ROUNDED,
        padding=(1, 2)
    )
    console.print(situation_panel)
    
    req_text = "\n".join(f"• {req}" for req in scenario.requirements)
    req_panel = Panel(
        req_text,
        title="[bold]Requirements[/bold]",
        border_style="cyan",
        box=box.ROUNDED,
        padding=(1, 2)
    )
    console.print(req_panel)
    console.print()


def prompt_scenario_response() -> str:
    """Collect a free-form response from the user."""
    console.print("[yellow]Type your solution (blank line to finish, /skip to skip, /q to quit):[/yellow]")
    lines: list[str] = []
    line: str
    while True:
        line = console.input("  > ").rstrip()
        if not line:
            break
        if line.strip().lower() == "/skip":
            return ""
        if line.strip().lower() in {"/q", "/quit"}:
            raise KeyboardInterrupt
        lines.append(line)
    return "\n".join(lines).strip()


def display_scenario_solution(scenario: ArchitectScenario) -> None:
    """Display recommended solution and key points."""
    solution_panel = Panel(
        Markdown(scenario.solution),
        title="[bold green]Recommended Solution[/bold green]",
        border_style="green",
        box=box.ROUNDED,
        padding=(1, 2)
    )
    console.print()
    console.print(solution_panel)
    
    points_text = "\n".join(f"• {point}" for point in scenario.key_points)
    points_panel = Panel(
        points_text,
        title="[bold yellow]Key Points to Remember[/bold yellow]",
        border_style="yellow",
        box=box.ROUNDED,
        padding=(1, 2)
    )
    console.print(points_panel)
    console.print()


def display_ai_review(review_text: str, model: str) -> None:
    """Display AI feedback for a user response."""
    panel = Panel(
        Markdown(review_text),
        title=f"[bold cyan]AI Review ({model})[/bold cyan]",
        border_style="bright_cyan",
        box=box.ROUNDED,
        padding=(1, 2)
    )
    console.print(panel)
    console.print()


def prompt_self_rating() -> int | None:
    """Ask user to self-rate their scenario answer for spaced repetition."""
    console.print("[yellow]How well did you answer? (for spaced repetition)[/yellow]")
    console.print("  [red]1[/red] = Missed key points")
    console.print("  [yellow]2[/yellow] = Partially correct")
    console.print("  [green]3[/green] = Nailed it")
    console.print("  [dim]0[/dim] = Skip rating")
    console.print()
    
    choice = IntPrompt.ask(
        "[cyan]Your rating[/cyan]",
        default=0
    )
    
    if choice == 0:
        return None
    return max(1, min(3, choice))


def show_quiz_summary(correct: int, total: int, exam_type: str) -> None:
    """Display quiz summary at the end."""
    color = EXAM_COLORS.get(exam_type, "white")
    percentage = (correct / total * 100) if total > 0 else 0
    
    if percentage >= 80:
        grade_style = "bold green"
        message = "Excellent work!"
    elif percentage >= 60:
        grade_style = "bold yellow"
        message = "Good progress, keep studying!"
    else:
        grade_style = "bold red"
        message = "Review this topic again."
    
    summary_text = Text()
    summary_text.append(f"\n{correct}", style=grade_style)
    summary_text.append(f" / {total} correct", style="white")
    summary_text.append(f"  ({percentage:.0f}%)\n\n", style="dim")
    summary_text.append(message, style=grade_style)
    
    panel = Panel(
        Align.center(summary_text),
        title=f"[{color}]Quiz Complete[/{color}]",
        border_style=color,
        box=box.ROUNDED,
        padding=(1, 2)
    )
    console.print()
    console.print(panel)
    console.print()


def show_scenarios_complete(total: int, exam_type: str) -> None:
    """Display completion message for scenarios."""
    color = EXAM_COLORS.get(exam_type, "white")
    
    summary_text = Text()
    summary_text.append(f"\nReviewed {total} scenario", style="white")
    summary_text.append("s" if total != 1 else "", style="white")
    summary_text.append("\n\nKeep practicing!", style="bold green")
    
    panel = Panel(
        Align.center(summary_text),
        title=f"[{color}]Scenarios Complete[/{color}]",
        border_style=color,
        box=box.ROUNDED,
        padding=(1, 2)
    )
    console.print()
    console.print(panel)
    console.print()


def display_lab(
    lab: Lab,
    lab_num: int,
    total: int,
    exam_type: str
) -> str:
    """
    Display a hands-on lab with all details.
    
    Returns:
        'continue' to proceed, 'quit' to exit
    """
    color = EXAM_COLORS.get(exam_type, "white")
    
    console.print()
    console.print(Align.center(_progress_bar(lab_num, total, color=color)))
    console.print(Rule(f"[{color}]Lab {lab_num} of {total}[/{color}]"))
    console.print()
    
    # Title and metadata
    title_text = Text()
    title_text.append(lab.title, style="bold")
    
    metadata = Text()
    metadata.append("Difficulty: ", style="dim")
    diff_colors = {"beginner": "green", "intermediate": "yellow", "advanced": "red"}
    metadata.append(lab.difficulty.capitalize(), style=diff_colors.get(lab.difficulty, "white"))
    metadata.append("  |  ", style="dim")
    metadata.append("Time: ", style="dim")
    metadata.append(lab.estimated_time, style="white")
    metadata.append("  |  ", style="dim")
    metadata.append("Services: ", style="dim")
    metadata.append(", ".join(lab.services), style="cyan")
    
    title_panel = Panel(
        Columns([Align.center(title_text), Align.center(metadata)], expand=True),
        border_style=color,
        box=box.ROUNDED,
        padding=(1, 2)
    )
    console.print(title_panel)
    
    # Objective
    objective_panel = Panel(
        Markdown(lab.objective),
        title="[bold]Objective[/bold]",
        border_style=color,
        box=box.ROUNDED,
        padding=(1, 2)
    )
    console.print(objective_panel)
    
    # Prerequisites
    if lab.prerequisites:
        prereq_text = "\n".join(f"• {p}" for p in lab.prerequisites)
        prereq_panel = Panel(
            prereq_text,
            title="[bold yellow]Prerequisites[/bold yellow]",
            border_style="yellow",
            box=box.ROUNDED,
            padding=(1, 2)
        )
        console.print(prereq_panel)
    
    # Requirements (what to build)
    req_text = "\n".join(f"{i}. {req}" for i, req in enumerate(lab.requirements, 1))
    req_panel = Panel(
        req_text,
        title="[bold cyan]Requirements[/bold cyan]",
        border_style="cyan",
        box=box.ROUNDED,
        padding=(1, 2)
    )
    console.print(req_panel)
    
    # Hints
    if lab.hints:
        console.print()
        hint_prompt = console.input(
            "[yellow]Need hints? Press Enter to show, or 's' to skip: [/yellow]"
        ).strip().lower()
        if hint_prompt != 's':
            hints_text = "\n".join(f"• {h}" for h in lab.hints)
            hints_panel = Panel(
                hints_text,
                title="[bold magenta]Hints[/bold magenta]",
                border_style="magenta",
                box=box.ROUNDED,
                padding=(1, 2)
            )
            console.print(hints_panel)
    
    # Validation criteria
    console.print()
    console.print("[bold]Validation Criteria[/bold] - How to verify your lab is complete:")
    for i, criteria in enumerate(lab.validation_criteria, 1):
        console.print(f"  [green]✓[/green] {criteria}")
    
    # Wait for user to complete the lab
    console.print()
    console.print(Rule(style="dim"))
    console.print()
    console.print("[bold yellow]Go build it in your AWS account![/bold yellow]")
    console.print("[dim]When you're done (or want to see the solution), press Enter.[/dim]")
    console.print()
    
    action = console.input("[cyan]Press Enter when ready, or 'q' to quit: [/cyan]").strip().lower()
    if action == 'q':
        return "quit"
    
    # Show solution overview
    console.print()
    solution_panel = Panel(
        Markdown(lab.solution_overview),
        title="[bold green]Solution Overview[/bold green]",
        border_style="green",
        box=box.ROUNDED,
        padding=(1, 2)
    )
    console.print(solution_panel)
    
    # Cleanup instructions
    if lab.cleanup:
        console.print()
        console.print("[bold red]Cleanup Steps[/bold red] - Don't forget to avoid ongoing charges!")
        for i, step in enumerate(lab.cleanup, 1):
            console.print(f"  {i}. {step}")
    
    return "continue"


def prompt_lab_complete() -> bool:
    """Ask if the user successfully completed the lab."""
    console.print()
    console.print("[yellow]Did you complete the lab successfully?[/yellow]")
    console.print("  [green]y[/green] = Yes, completed it")
    console.print("  [red]n[/red] = No, need more practice")
    console.print()
    
    while True:
        choice = Prompt.ask(
            "[cyan]Your answer (y/n)[/cyan]",
            default="n"
        ).strip().lower()
        
        if choice in ('y', 'yes'):
            return True
        if choice in ('n', 'no'):
            return False
        console.print("[red]Please enter 'y' or 'n'[/red]")


def show_labs_complete(completed: int, total: int, exam_type: str) -> None:
    """Display completion message for labs."""
    color = EXAM_COLORS.get(exam_type, "white")
    
    percentage = (completed / total * 100) if total > 0 else 0
    
    summary_text = Text()
    summary_text.append(f"\nCompleted {completed}", style="bold green")
    summary_text.append(f" / {total} lab", style="white")
    summary_text.append("s" if total != 1 else "", style="white")
    summary_text.append(f"  ({percentage:.0f}%)\n\n", style="dim")
    
    if percentage >= 80:
        summary_text.append("Excellent hands-on practice!", style="bold green")
    elif percentage >= 50:
        summary_text.append("Good progress, keep building!", style="bold yellow")
    else:
        summary_text.append("Practice makes perfect!", style="bold cyan")
    
    panel = Panel(
        Align.center(summary_text),
        title=f"[{color}]Labs Complete[/{color}]",
        border_style=color,
        box=box.ROUNDED,
        padding=(1, 2)
    )
    console.print()
    console.print(panel)
    console.print()


def theme_menu() -> str | None:
    """Select a theme for UI accents."""
    console.print(f"[{_theme_value('accent', 'bright_cyan')}]Select theme[/]\n")
    table = Table(
        show_header=True,
        header_style=_theme_value("header", "bold magenta"),
        box=box.SIMPLE_HEAVY,
        padding=(0, 2)
    )
    table.add_column("#", style="dim", width=4, justify="right")
    table.add_column("Theme", style="bold")
    table.add_column("Description")

    table.add_row("[1]", "Dark", "[dim]High contrast on dark terminals[/dim]")
    table.add_row("[2]", "Light", "[dim]Softer accents on light terminals[/dim]")
    table.add_row("[0]", f"[{_theme_value('muted', 'dim')}]Skip[/]")

    panel = Panel(
        table,
        title=f"[{_theme_value('accent', 'bright_cyan')}]Theme[/]",
        border_style=_theme_value("accent", "bright_cyan"),
        box=box.ROUNDED,
        padding=(1, 1)
    )
    console.print(panel)
    console.print()

    choice = IntPrompt.ask(
        "[cyan]Enter your choice[/cyan]",
        default=0
    )
    if choice == 1:
        return "dark"
    if choice == 2:
        return "light"
    return None


def main_menu() -> str | None:
    """Display the main menu."""
    # Get due count for display
    tracker = ProgressTracker()
    stats = tracker.get_stats()
    due_label = f" [red]({stats['due_count']} due)[/red]" if stats['due_count'] > 0 else ""
    
    console.print(f"[{_theme_value('accent', 'bright_cyan')}]Select an option[/]\n")
    table = Table(
        show_header=True,
        header_style=_theme_value("header", "bold magenta"),
        box=box.SIMPLE_HEAVY,
        padding=(0, 2)
    )
    table.add_column("#", style="dim", width=4, justify="right")
    table.add_column("Action", style="bold")
    table.add_column("Description")

    table.add_row("[1]", f"Mixed Quiz{due_label}", "[dim]Random questions from all topics[/dim]")
    table.add_row("[2]", "By Exam", "[dim]Filter by certification focus[/dim]")
    table.add_row("[3]", "By Topic", "[dim]Pick a specific topic[/dim]")
    table.add_row("[4]", "Progress", "[dim]View spaced repetition stats[/dim]")
    table.add_row("[5]", "Settings", "[dim]Theme, AI, and preferences[/dim]")
    table.add_row("[0]", f"[{_theme_value('muted', 'dim')}]Exit[/]")

    panel = Panel(
        table,
        title=f"[{_theme_value('accent', 'bright_cyan')}]Main Menu[/]",
        border_style=_theme_value("accent", "bright_cyan"),
        box=box.ROUNDED,
        padding=(1, 1)
    )
    console.print(panel)
    console.print()

    choice = IntPrompt.ask(
        "[cyan]Enter your choice[/cyan]",
        default=0
    )
    if choice == 1:
        return "mixed"
    if choice == 2:
        return "by_exam"
    if choice == 3:
        return "by_topic"
    if choice == 4:
        return "progress"
    if choice == 5:
        return "settings"
    return None


def exam_menu(topics: list[TopicInfo]) -> str | None:
    """
    Display exam category selection with aggregated counts.
    
    Returns:
        Selected exam type or None if cancelled
    """
    # Folders that are not actual certification exams (supplementary content)
    non_exam_folders: set[str] = {"data"}
    
    # Aggregate by exam
    exam_stats: dict[str, dict[str, int]] = {}
    for name, exam, path, quick, scenario, lab in topics:
        if exam in non_exam_folders:
            continue  # Skip non-exam folders
        if exam not in exam_stats:
            exam_stats[exam] = {"topics": 0, "quick": 0, "scenarios": 0, "labs": 0}
        exam_stats[exam]["topics"] += 1
        exam_stats[exam]["quick"] += quick
        exam_stats[exam]["scenarios"] += scenario
        exam_stats[exam]["labs"] += lab
    
    # Sort exams for consistent ordering (by exam code)
    exam_order = ["networking", "security", "architect", "data_engineer", "cloudops", "associate"]
    sorted_exams = [e for e in exam_order if e in exam_stats]
    # Add any other exams not in our predefined order
    sorted_exams += [e for e in exam_stats if e not in exam_order]
    
    console.print(f"[{_theme_value('accent', 'bright_cyan')}]Select an exam[/]\n")
    
    table = Table(
        show_header=True,
        header_style=_theme_value("header", "bold magenta"),
        box=box.SIMPLE_HEAVY,
        padding=(0, 2)
    )
    table.add_column("#", style="dim", width=4, justify="right")
    table.add_column("Exam", style="bold")
    table.add_column("Topics", style="dim", justify="right")
    table.add_column("Q/S/L", style="dim", justify="right")
    
    for i, exam in enumerate(sorted_exams, 1):
        stats = exam_stats[exam]
        color = EXAM_COLORS.get(exam, "white")
        table.add_row(
            f"[{i}]",
            f"[{color}]{get_exam_display_name(exam)}[/{color}]",
            str(stats["topics"]),
            f"{stats['quick']}/{stats['scenarios']}/{stats['labs']}"
        )
    
    table.add_row("[0]", f"[{_theme_value('muted', 'dim')}]Back[/]", "", "")
    
    panel = Panel(
        table,
        title=f"[{_theme_value('accent', 'bright_cyan')}]Exams[/]",
        border_style=_theme_value("accent", "bright_cyan"),
        box=box.ROUNDED,
        padding=(1, 1)
    )
    console.print(panel)
    console.print()
    
    choice = IntPrompt.ask(
        "[cyan]Enter your choice[/cyan]",
        default=0
    )
    
    if choice == 0 or choice > len(sorted_exams):
        return None
    
    return sorted_exams[choice - 1]


def exam_topics_menu(
    topics: list[TopicInfo],
    exam_filter: str
) -> tuple[str, list[str]] | None:
    """
    Display topics for a specific exam with 'Mix all' option.
    
    Returns:
        ("mix", [list of file paths]) for mix mode,
        ("single", [file_path]) for single topic,
        or None if cancelled
    """
    # Filter topics by exam
    filtered = [(n, e, p, q, s, l) for n, e, p, q, s, l in topics if e == exam_filter]
    
    if not filtered:
        console.print(f"[yellow]No topics found for {exam_filter}[/yellow]")
        return None
    
    # Calculate totals
    total_quick = sum(q for _, _, _, q, _, _ in filtered)
    total_scenarios = sum(s for _, _, _, _, s, _ in filtered)
    total_labs = sum(l for _, _, _, _, _, l in filtered)
    
    color = EXAM_COLORS.get(exam_filter, "white")
    
    console.print(f"[{_theme_value('accent', 'bright_cyan')}]Select a topic[/]\n")
    
    table = Table(
        show_header=True,
        header_style=_theme_value("header", "bold magenta"),
        box=box.SIMPLE_HEAVY,
        padding=(0, 2)
    )
    table.add_column("#", style="dim", width=4, justify="right")
    table.add_column("Topic", style="bold")
    table.add_column("Q/S/L", style="dim", justify="right")
    
    # Mix all option first
    table.add_row(
        "[1]",
        f"[{color}]Mix all topics[/{color}]",
        f"{total_quick}/{total_scenarios}/{total_labs}"
    )
    
    # Individual topics
    for i, (name, _, _, quick, scenario, lab) in enumerate(filtered, 2):
        table.add_row(
            f"[{i}]",
            name,
            f"{quick}/{scenario}/{lab}"
        )
    
    table.add_row("[0]", f"[{_theme_value('muted', 'dim')}]Back[/]", "")
    
    panel = Panel(
        table,
        title=f"[{color}]{get_exam_display_name(exam_filter)}[/{color}]",
        border_style=color,
        box=box.ROUNDED,
        padding=(1, 1)
    )
    console.print(panel)
    console.print()
    
    choice = IntPrompt.ask(
        "[cyan]Enter your choice[/cyan]",
        default=0
    )
    
    if choice == 0:
        return None
    
    if choice == 1:
        # Mix all topics in this exam
        return ("mix", [p for _, _, p, _, _, _ in filtered])
    
    if choice > len(filtered) + 1:
        return None
    
    # Single topic (choice - 2 because we added mix option at index 1)
    _, _, path, _, _, _ = filtered[choice - 2]
    return ("single", [path])


def settings_menu(settings: Settings) -> bool:
    """Display settings and allow updates. Returns True if changed."""
    changed: bool = False
    while True:
        console.print(f"[{_theme_value('accent', 'bright_cyan')}]Settings[/]\n")
        table = Table(
            show_header=True,
            header_style=_theme_value("header", "bold magenta"),
            box=box.SIMPLE_HEAVY,
            padding=(0, 2)
        )
        table.add_column("#", style="dim", width=4, justify="right")
        table.add_column("Setting", style="bold")
        table.add_column("Value")

        theme_label = "Dark" if settings.theme == "dark" else "Light"
        ai_label = "On" if settings.ai_enabled else "Off"
        key_label = "Set" if settings.ai_api_key else "Not set"

        table.add_row("[1]", "Theme", theme_label)
        table.add_row("[2]", "AI Review", ai_label)
        table.add_row("[3]", "OpenAI Model", settings.ai_model)
        table.add_row("[4]", "OpenAI API Key", key_label)
        table.add_row("[5]", "Test API Key", "[dim]Validate key with OpenAI[/dim]")
        table.add_row("[0]", f"[{_theme_value('muted', 'dim')}]Back[/]", "")

        panel = Panel(
            table,
            title=f"[{_theme_value('accent', 'bright_cyan')}]Preferences[/]",
            border_style=_theme_value("accent", "bright_cyan"),
            box=box.ROUNDED,
            padding=(1, 1)
        )
        console.print(panel)
        console.print()

        choice = IntPrompt.ask(
            "[cyan]Enter your choice[/cyan]",
            default=0
        )

        if choice == 0:
            return changed
        if choice == 1:
            new_theme = theme_menu()
            if new_theme and new_theme != settings.theme:
                settings.theme = new_theme
                set_theme(new_theme)
                changed = True
        elif choice == 2:
            settings.ai_enabled = not settings.ai_enabled
            changed = True
        elif choice == 3:
            model = Prompt.ask(
                "[cyan]OpenAI model[/cyan]",
                default=settings.ai_model or "gpt-4o-mini"
            ).strip()
            if model and model != settings.ai_model:
                settings.ai_model = model
                changed = True
        elif choice == 4:
            key = Prompt.ask(
                "[cyan]OpenAI API key (leave blank to clear)[/cyan]",
                password=True,
                default=""
            )
            if key != settings.ai_api_key:
                settings.ai_api_key = key.strip()
                changed = True
        elif choice == 5:
            ok, message = test_openai_key(settings.ai_api_key, settings.ai_model)
            color = "green" if ok else "red"
            console.print(f"[{color}]{message}[/{color}]\n")


def show_no_questions(mode: str) -> None:
    """Display message when no questions available."""
    mode_names = {
        "quick": "quick questions",
        "scenario": "scenarios",
        "lab": "labs"
    }
    mode_name = mode_names.get(mode, mode)
    console.print(f"\n[yellow]No {mode_name} available for this topic yet.[/yellow]\n")
    Prompt.ask("[dim]Press Enter to continue[/dim]")


def show_progress_stats() -> None:
    """Display spaced repetition progress statistics."""
    tracker: ProgressTracker = ProgressTracker()
    stats: dict[str, int | float] = tracker.get_stats()
    topic_stats: dict[str, dict[str, int]] = tracker.get_topic_stats()
    
    # Overall stats panel
    overall = Text()
    overall.append("\n")
    overall.append(f"Questions Attempted: ", style="white")
    overall.append(f"{stats['questions_attempted']}\n", style="bold")
    overall.append(f"Total Attempts: ", style="white")
    overall.append(f"{stats['total_attempts']}\n", style="bold")
    overall.append(f"Overall Accuracy: ", style="white")
    accuracy_color = "green" if stats['accuracy'] >= 70 else "yellow" if stats['accuracy'] >= 50 else "red"
    overall.append(f"{stats['accuracy']:.1f}%\n", style=f"bold {accuracy_color}")
    overall.append(f"\nDue for Review: ", style="white")
    due_color = "red" if stats['due_count'] > 10 else "yellow" if stats['due_count'] > 0 else "green"
    overall.append(f"{stats['due_count']}\n", style=f"bold {due_color}")
    overall.append(f"Mastered (3+ correct): ", style="white")
    overall.append(f"{stats['mastered_count']}\n", style="bold green")
    
    overall_panel = Panel(
        overall,
        title=f"[{_theme_value('accent', 'bright_cyan')}]Overall Progress[/]",
        border_style=_theme_value("accent", "bright_cyan"),
        box=box.ROUNDED,
        padding=(0, 2)
    )
    console.print(overall_panel)
    console.print()
    
    if topic_stats:
        # Topic breakdown table
        table = Table(
            show_header=True,
            header_style=_theme_value("header", "bold magenta"),
            box=box.SIMPLE_HEAVY,
            padding=(0, 2)
        )
        table.add_column("Topic", style="bold")
        table.add_column("Attempts", justify="right")
        table.add_column("Accuracy", justify="right")
        table.add_column("Due", justify="right")
        table.add_column("Mastered", justify="right")
        
        for topic_name, data in sorted(topic_stats.items()):
            accuracy = (data['correct'] / data['attempts'] * 100) if data['attempts'] > 0 else 0
            acc_color = "green" if accuracy >= 70 else "yellow" if accuracy >= 50 else "red"
            due_color = "red" if data['due'] > 5 else "yellow" if data['due'] > 0 else "green"
            
            table.add_row(
                topic_name,
                str(data['attempts']),
                f"[{acc_color}]{accuracy:.0f}%[/{acc_color}]",
                f"[{due_color}]{data['due']}[/{due_color}]",
                f"[green]{data['mastered']}[/green]"
            )
        
        topic_panel = Panel(
            table,
            title=f"[{_theme_value('accent', 'bright_cyan')}]By Topic[/]",
            border_style=_theme_value("accent", "bright_cyan"),
            box=box.ROUNDED,
            padding=(1, 1)
        )
        console.print(topic_panel)
    else:
        console.print("[dim]No progress recorded yet. Start answering questions![/dim]")
    
    console.print()
    Prompt.ask("[dim]Press Enter to continue[/dim]")


def clear_screen() -> None:
    """Clear the terminal screen."""
    console.clear()
