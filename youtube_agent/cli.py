"""
CLI interface for the YouTube AI Agent.

Usage:
    python -m youtube_agent.cli --video URL [--codebase PATH]
    python -m youtube_agent.cli --interactive [--codebase PATH]
"""

import asyncio
import argparse
import sys
from pathlib import Path
from typing import Optional

from rich.console import Console
from rich.markdown import Markdown
from rich.panel import Panel
from rich.prompt import Prompt

from .agent import youtube_agent, YouTubeAgentDependencies


console = Console()


async def analyze_video(video_url: str, codebase_path: Optional[str] = None) -> str:
    """
    Analyze a YouTube video and optionally compare with codebase.

    Args:
        video_url: YouTube video URL
        codebase_path: Optional path to codebase for improvement suggestions

    Returns:
        Analysis result string
    """
    deps = YouTubeAgentDependencies(
        codebase_path=codebase_path
    )

    prompt = f"""
Analyze this YouTube video about AI techniques: {video_url}

Please:
1. First, fetch the video transcript using the get_video_transcript tool
2. Analyze the transcript content to identify AI topics
3. Create a comprehensive content breakdown with:
   - Executive summary
   - Main topics covered
   - Key AI insights with techniques and tools mentioned
   - Actionable items with step-by-step instructions
   - Key takeaways
   - Related concepts to explore
"""

    if codebase_path:
        prompt += f"""
4. Scan the codebase at {codebase_path}
5. Find code patterns in the codebase
6. Based on the video insights, suggest specific improvements to the codebase
7. Create formatted improvement suggestions
"""

    result = await youtube_agent.run(prompt, deps=deps)
    return result.output


async def interactive_mode(codebase_path: Optional[str] = None):
    """Run the agent in interactive mode."""
    console.print(Panel(
        "[bold cyan]YouTube AI Agent[/bold cyan]\n\n"
        "Analyze YouTube videos about AI and get actionable insights.\n"
        "Your learnings can be applied to improve your codebase.\n\n"
        "Commands:\n"
        "  [bold]video <url>[/bold] - Analyze a YouTube video\n"
        "  [bold]batch <url1> <url2> ...[/bold] - Analyze multiple videos\n"
        "  [bold]scan[/bold] - Scan the codebase for patterns\n"
        "  [bold]help[/bold] - Show this help message\n"
        "  [bold]quit[/bold] - Exit the agent\n\n"
        f"Codebase: {codebase_path or 'Not set (use --codebase to specify)'}",
        title="Welcome",
        border_style="cyan"
    ))

    deps = YouTubeAgentDependencies(codebase_path=codebase_path)

    while True:
        try:
            user_input = Prompt.ask("\n[bold green]You[/bold green]")

            if not user_input.strip():
                continue

            lower_input = user_input.lower().strip()

            if lower_input in ("quit", "exit", "q"):
                console.print("[yellow]Goodbye![/yellow]")
                break

            if lower_input == "help":
                console.print(Panel(
                    "Commands:\n"
                    "  [bold]video <url>[/bold] - Analyze a YouTube video\n"
                    "  [bold]batch <url1> <url2> ...[/bold] - Analyze multiple videos\n"
                    "  [bold]scan[/bold] - Scan the codebase for patterns\n"
                    "  [bold]quit[/bold] - Exit the agent\n\n"
                    "You can also ask questions or give instructions directly.",
                    title="Help",
                    border_style="blue"
                ))
                continue

            # Process the user input with the agent
            console.print("\n[bold blue]Agent[/bold blue]: Thinking...", end="")

            result = await youtube_agent.run(user_input, deps=deps)

            console.print("\r" + " " * 50 + "\r", end="")  # Clear "Thinking..."

            # Render as markdown if it looks like markdown
            output = result.output
            if output.startswith("#") or "```" in output or "**" in output:
                console.print(Markdown(output))
            else:
                console.print(f"\n[bold blue]Agent[/bold blue]: {output}")

        except KeyboardInterrupt:
            console.print("\n[yellow]Interrupted. Type 'quit' to exit.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {e}[/red]")


async def main():
    """Main entry point for the CLI."""
    parser = argparse.ArgumentParser(
        description="YouTube AI Agent - Learn from AI videos and improve your code"
    )
    parser.add_argument(
        "--video", "-v",
        type=str,
        help="YouTube video URL to analyze"
    )
    parser.add_argument(
        "--codebase", "-c",
        type=str,
        help="Path to codebase for improvement suggestions"
    )
    parser.add_argument(
        "--interactive", "-i",
        action="store_true",
        help="Run in interactive mode"
    )
    parser.add_argument(
        "--output", "-o",
        type=str,
        help="Output file for analysis results (markdown)"
    )

    args = parser.parse_args()

    # Validate codebase path if provided
    if args.codebase:
        codebase = Path(args.codebase)
        if not codebase.exists():
            console.print(f"[red]Error: Codebase path does not exist: {args.codebase}[/red]")
            sys.exit(1)
        args.codebase = str(codebase.absolute())

    # Run in the appropriate mode
    if args.video:
        console.print(f"[cyan]Analyzing video: {args.video}[/cyan]")
        if args.codebase:
            console.print(f"[cyan]Codebase: {args.codebase}[/cyan]")

        console.print("[yellow]This may take a moment...[/yellow]\n")

        result = await analyze_video(args.video, args.codebase)

        if args.output:
            with open(args.output, "w") as f:
                f.write(result)
            console.print(f"\n[green]Analysis saved to: {args.output}[/green]")
        else:
            console.print(Markdown(result))

    elif args.interactive:
        await interactive_mode(args.codebase)

    else:
        parser.print_help()
        console.print("\n[yellow]Tip: Use --video URL or --interactive to start[/yellow]")


def run():
    """Entry point for the CLI."""
    asyncio.run(main())


if __name__ == "__main__":
    run()
