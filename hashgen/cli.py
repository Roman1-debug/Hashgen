#!/usr/bin/env python3
"""
hashgen CLI - Professional multi-algorithm hash generator
"""

import sys
import os
import argparse
import json
from pathlib import Path
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.progress import Progress, SpinnerColumn, TextColumn, BarColumn, TaskProgressColumn
from rich import box

from hashgen.core import HashEngine
from hashgen import __version__


console = Console()


BANNER = """
[cyan]
            
        
      
      
        
           
[/cyan]
[dim]Multi-Algorithm Hash Generator | v{version}[/dim]
"""


def print_banner(quiet: bool = False):
    """Print the tool banner."""
    if not quiet:
        console.print(BANNER.format(version=__version__))


def format_size(size_bytes: int) -> str:
    """Format file size in human-readable format."""
    for unit in ['B', 'KB', 'MB', 'GB']:
        if size_bytes < 1024.0:
            return f"{size_bytes:.2f} {unit}"
        size_bytes /= 1024.0
    return f"{size_bytes:.2f} TB"


def hash_text_mode(args):
    """Handle text hashing mode."""
    engine = HashEngine()
    
    # Get text input
    if args.text:
        text = args.text
    else:
        console.print("[cyan]Enter text to hash (Ctrl+D or Ctrl+Z to finish):[/cyan]")
        try:
            text = sys.stdin.read()
        except KeyboardInterrupt:
            console.print("\n[yellow]⚠[/yellow] Operation cancelled")
            return 1
    
    # Hash with all algorithms or specific one
    if args.all:
        if not args.quiet:
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=console,
                transient=True
            ) as progress:
                task = progress.add_task("Generating hashes...", total=None)
                result = engine.hash_multiple_algorithms(text=text)
        else:
            result = engine.hash_multiple_algorithms(text=text)
        
        if not result["success"]:
            console.print(f"[red]✗[/red] Error: {result['error']}")
            return 1
        
        # Display results
        if args.output == "json":
            console.print(json.dumps(result, indent=2))
        else:
            console.print(f"\n[green]✓[/green] Text hashed successfully!")
            console.print(f"[dim]Input Length:[/dim] [yellow]{len(text)} bytes[/yellow]\n")
            
            table = Table(box=box.ROUNDED, show_header=True, header_style="bold cyan")
            table.add_column("Algorithm", style="cyan", width=12)
            table.add_column("Hash Value", style="green")
            
            for alg in ['md5', 'sha1', 'sha256', 'sha512']:
                table.add_row(alg.upper(), result['results'][alg]['hash_value'])
            
            console.print(table)
    else:
        # Single algorithm
        if not args.quiet:
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                console=console,
                transient=True
            ) as progress:
                task = progress.add_task(f"Generating {args.algorithm.upper()} hash...", total=None)
                result = engine.hash_text(text, args.algorithm)
        else:
            result = engine.hash_text(text, args.algorithm)
        
        if not result["success"]:
            console.print(f"[red]✗[/red] Error: {result['error']}")
            return 1
        
        # Display result
        if args.output == "json":
            console.print(json.dumps(result, indent=2))
        else:
            console.print(f"\n[green]✓[/green] Hash generated successfully!")
            console.print(f"[dim]Algorithm:[/dim] [yellow]{result['algorithm'].upper()}[/yellow]")
            console.print(f"[dim]Input Length:[/dim] [yellow]{result['input_length']} bytes[/yellow]\n")
            
            panel = Panel(
                result['hash_value'],
                title=f"[cyan]{result['algorithm'].upper()} Hash[/cyan]",
                border_style="green",
                box=box.ROUNDED
            )
            console.print(panel)
    
    return 0


def hash_file_mode(args):
    """Handle file hashing mode."""
    engine = HashEngine()
    
    # Validate file
    if not os.path.exists(args.file):
        console.print(f"[red]✗[/red] File not found: {args.file}")
        return 1
    
    # Hash with all algorithms or specific one
    if args.all:
        if not args.quiet:
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                BarColumn(),
                TaskProgressColumn(),
                console=console
            ) as progress:
                task = progress.add_task("Generating hashes...", total=100)
                result = engine.hash_multiple_algorithms(file_path=args.file)
                progress.update(task, completed=100)
        else:
            result = engine.hash_multiple_algorithms(file_path=args.file)
        
        if not result["success"]:
            console.print(f"[red]✗[/red] Error: {result['error']}")
            return 1
        
        # Display results
        if args.output == "json":
            console.print(json.dumps(result, indent=2))
        else:
            file_size = result['results']['md5']['file_size']
            console.print(f"\n[green]✓[/green] File hashed successfully!")
            console.print(f"[dim]File:[/dim] [cyan]{args.file}[/cyan]")
            console.print(f"[dim]Size:[/dim] [yellow]{format_size(file_size)}[/yellow]\n")
            
            table = Table(box=box.ROUNDED, show_header=True, header_style="bold cyan")
            table.add_column("Algorithm", style="cyan", width=12)
            table.add_column("Hash Value", style="green")
            
            for alg in ['md5', 'sha1', 'sha256', 'sha512']:
                table.add_row(alg.upper(), result['results'][alg]['hash_value'])
            
            console.print(table)
    else:
        # Single algorithm
        if not args.quiet:
            with Progress(
                SpinnerColumn(),
                TextColumn("[progress.description]{task.description}"),
                BarColumn(),
                TaskProgressColumn(),
                console=console
            ) as progress:
                task = progress.add_task(f"Generating {args.algorithm.upper()} hash...", total=100)
                result = engine.hash_file(args.file, args.algorithm)
                progress.update(task, completed=100)
        else:
            result = engine.hash_file(args.file, args.algorithm)
        
        if not result["success"]:
            console.print(f"[red]✗[/red] Error: {result['error']}")
            return 1
        
        # Display result
        if args.output == "json":
            console.print(json.dumps(result, indent=2))
        else:
            console.print(f"\n[green]✓[/green] Hash generated successfully!")
            console.print(f"[dim]Algorithm:[/dim] [yellow]{result['algorithm'].upper()}[/yellow]")
            console.print(f"[dim]File:[/dim] [cyan]{result['file_path']}[/cyan]")
            console.print(f"[dim]Size:[/dim] [yellow]{format_size(result['file_size'])}[/yellow]\n")
            
            panel = Panel(
                result['hash_value'],
                title=f"[cyan]{result['algorithm'].upper()} Hash[/cyan]",
                border_style="green",
                box=box.ROUNDED
            )
            console.print(panel)
    
    return 0


def main():
    """Main CLI entry point."""
    parser = argparse.ArgumentParser(
        description="hashgen - Professional multi-algorithm hash generator",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  # Hash text with SHA256 (default)
  hashgen -t "Hello World"
  echo "Hello World" | hashgen
  
  # Hash text with specific algorithm
  hashgen -t "Secret" -a md5
  
  # Hash text with all algorithms
  hashgen -t "Data" --all
  
  # Hash file with SHA256
  hashgen -f document.pdf
  
  # Hash file with all algorithms
  hashgen -f image.jpg --all
  
  # JSON output
  hashgen -f file.zip --all -o json

Supported Algorithms:
  MD5, SHA1, SHA256, SHA512
        """
    )
    
    parser.add_argument("--version", action="version", version=f"hashgen v{__version__}")
    
    # Input group
    input_group = parser.add_mutually_exclusive_group(required=False)
    input_group.add_argument("-t", "--text", help="Text to hash")
    input_group.add_argument("-f", "--file", help="File to hash")
    
    # Options
    parser.add_argument(
        "-a", "--algorithm",
        choices=["md5", "sha1", "sha256", "sha512"],
        default="sha256",
        help="Hash algorithm [default: sha256]"
    )
    
    parser.add_argument(
        "--all",
        action="store_true",
        help="Generate hashes with all algorithms"
    )
    
    parser.add_argument(
        "-o", "--output",
        choices=["text", "json"],
        default="text",
        help="Output format [default: text]"
    )
    
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Verbose output"
    )
    
    parser.add_argument(
        "-q", "--quiet",
        action="store_true",
        help="Quiet mode (no banner)"
    )
    
    args = parser.parse_args()
    
    # Print banner
    print_banner(args.quiet or args.output == "json")
    
    # Route to appropriate handler
    try:
        if args.file:
            return hash_file_mode(args)
        elif args.text:
            return hash_text_mode(args)
        else:
            # Read from stdin
            console.print("[cyan]Enter text to hash (Ctrl+D or Ctrl+Z to finish):[/cyan]")
            try:
                args.text = sys.stdin.read()
                return hash_text_mode(args)
            except KeyboardInterrupt:
                console.print("\n[yellow]⚠[/yellow] Operation cancelled")
                return 1
    
    except KeyboardInterrupt:
        console.print("\n[yellow]⚠[/yellow] Operation cancelled by user")
        return 1
    
    except Exception as e:
        console.print(f"[red]✗[/red] Unexpected error: {str(e)}")
        if args.verbose:
            import traceback
            console.print(traceback.format_exc())
        return 1


if __name__ == "__main__":
    sys.exit(main())

