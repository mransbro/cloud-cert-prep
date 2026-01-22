#!/usr/bin/env python3
"""AWS Certification Study CLI - Main entry point."""

from __future__ import annotations

import sys

from models import TopicData
from settings import Settings
from ui import (
    console,
    display_banner,
    topic_menu,
    mode_menu,
    clear_screen,
    show_loading,
    set_theme,
    main_menu,
    settings_menu,
    exam_menu,
    exam_topics_menu,
    show_progress_stats
)
from quiz import (
    discover_topics,
    load_topic,
    load_multiple_topics,
    merge_topics,
    run_quick_quiz,
    run_scenarios,
    run_labs
)
from settings import load_settings, save_settings


def run_quiz_session(topic: TopicData, mode: str, settings: Settings) -> None:
    """Run a quiz session with the given topic and mode."""
    clear_screen()
    display_banner()
    show_loading("Preparing your session...", 0.35)
    
    if mode == "quick":
        run_quick_quiz(topic)
    elif mode == "scenario":
        run_scenarios(topic, settings=settings)
    elif mode == "lab":
        run_labs(topic)


def main() -> None:
    """Main application loop."""
    try:
        settings = load_settings()
        set_theme(settings.theme)

        while True:
            clear_screen()
            display_banner()
            action = main_menu()
            
            if action is None:
                console.print("\n[cyan]Goodbye! Keep studying![/cyan]\n")
                return

            if action == "settings":
                if settings_menu(settings):
                    save_settings(settings)
                continue
            
            if action == "progress":
                show_progress_stats()
                continue

            # Discover available topics
            topics = discover_topics()
            if not topics:
                console.print("[yellow]No question files found![/yellow]")
                console.print("[dim]Add JSON files to the questions/ directory.[/dim]")
                console.print()
                return
            
            # Handle different navigation modes
            if action == "mixed":
                # Mix all topics
                all_paths = [p for _, _, p, _, _, _ in topics]
                loaded = load_multiple_topics(all_paths)
                if not loaded:
                    continue
                merged = merge_topics(loaded, "All Topics Mix")
                
                mode = mode_menu()
                if mode is None:
                    continue
                
                run_quiz_session(merged, mode, settings)
            
            elif action == "by_exam":
                # Show exam selection
                selected_exam = exam_menu(topics)
                if selected_exam is None:
                    continue
                
                # Show topics for that exam
                result = exam_topics_menu(topics, selected_exam)
                if result is None:
                    continue
                
                selection_type, paths = result
                loaded = load_multiple_topics(paths)
                if not loaded:
                    continue
                
                if selection_type == "mix":
                    merged = merge_topics(loaded, f"{selected_exam.title()} Mix")
                    topic = merged
                else:
                    topic = loaded[0]
                
                mode = mode_menu()
                if mode is None:
                    continue
                
                run_quiz_session(topic, mode, settings)
            
            elif action == "by_topic":
                # Original flat topic list
                selection = topic_menu(topics)
                if selection is None:
                    continue
                
                exam_type, file_path = selection
                
                topic = load_topic(file_path)
                if topic is None:
                    continue
                
                mode = mode_menu()
                if mode is None:
                    continue
                
                run_quiz_session(topic, mode, settings)
    
    except KeyboardInterrupt:
        console.print("\n\n[cyan]Goodbye! Keep studying![/cyan]\n")
        sys.exit(0)


if __name__ == "__main__":
    main()
