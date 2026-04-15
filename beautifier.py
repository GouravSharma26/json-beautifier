#!/usr/bin/env python3
"""
JSON Beautifier - Format, validate, and colorize JSON with a clean terminal UI.
"""
import json
import sys
from pathlib import Path
import click
from pygments import highlight
from pygments.lexers import JsonLexer
from pygments.formatters import TerminalTrueColorFormatter
from pygments.style import Style
from pygments.token import String, Number, Name, Keyword


class DarkStyle(Style):
    """Custom dark theme for JSON output."""
    background_color = "#1e1e1e"
    styles = {
        String: "#98c379",      # green
        Number: "#61afef",      # blue
        Name.Tag: "#e5c07b",    # yellow
        Keyword: "#c678dd",     # purple
    }


@click.group()
def cli():
    """JSON Beautifier - Format, validate, and colorize JSON."""
    pass


@cli.command()
@click.argument("json_input", required=False)
@click.option(
    "-f",
    "--file",
    "json_file",
    type=click.Path(exists=True),
    help="Read JSON from file instead of argument",
)
@click.option(
    "-i",
    "--indent",
    type=int,
    default=2,
    help="Indentation spaces (default: 2)",
)
@click.option(
    "-o",
    "--output",
    type=click.Path(),
    help="Save beautified JSON to file",
)
@click.option(
    "--no-color",
    is_flag=True,
    help="Disable syntax highlighting",
)
def format(json_input, json_file, indent, output, no_color):
    """Format and beautify JSON with syntax highlighting."""
    
    # Get JSON source
    if json_file:
        try:
            json_string = Path(json_file).read_text()
        except FileNotFoundError:
            click.echo(click.style(f"❌ File not found: {json_file}", fg="red"), err=True)
            sys.exit(1)
    elif json_input:
        json_string = json_input
    else:
        click.echo(click.style("ℹ️  Reading JSON from stdin... (Ctrl+D to finish)", fg="blue"))
        json_string = sys.stdin.read()
    
    # Validate and parse JSON
    try:
        data = json.loads(json_string)
    except json.JSONDecodeError as e:
        click.echo(click.style(f"❌ Invalid JSON: {e.msg} at line {e.lineno}", fg="red"), err=True)
        sys.exit(1)
    
    # Beautify
    beautified = json.dumps(data, indent=indent)
    
    # Output
    if no_color:
        output_text = beautified
    else:
        output_text = highlight(beautified, JsonLexer(), TerminalTrueColorFormatter(style=DarkStyle))
    
    if output:
        Path(output).write_text(beautified)
        click.echo(click.style(f"✅ Saved to {output}", fg="green"))
    else:
        click.echo(output_text)


@cli.command()
@click.argument("json_input", required=False)
@click.option(
    "-f",
    "--file",
    "json_file",
    type=click.Path(exists=True),
    help="Validate JSON from file",
)
def validate(json_input, json_file):
    """Validate JSON structure and report errors."""
    
    # Get JSON source
    if json_file:
        try:
            json_string = Path(json_file).read_text()
        except FileNotFoundError:
            click.echo(click.style(f"❌ File not found: {json_file}", fg="red"), err=True)
            sys.exit(1)
    elif json_input:
        json_string = json_input
    else:
        click.echo(click.style("ℹ️  Reading JSON from stdin... (Ctrl+D to finish)", fg="blue"))
        json_string = sys.stdin.read()
    
    # Validate
    try:
        data = json.loads(json_string)
        click.echo(click.style("✅ Valid JSON!", fg="green"))
        click.echo(click.style(f"Type: {type(data).__name__}", fg="cyan"))
        
        if isinstance(data, dict):
            click.echo(click.style(f"Keys: {len(data)}", fg="cyan"))
        elif isinstance(data, list):
            click.echo(click.style(f"Items: {len(data)}", fg="cyan"))
    except json.JSONDecodeError as e:
        click.echo(click.style(f"❌ Invalid JSON:", fg="red"), err=True)
        click.echo(click.style(f"   Error: {e.msg}", fg="red"), err=True)
        click.echo(click.style(f"   Line: {e.lineno}, Column: {e.colno}", fg="red"), err=True)
        sys.exit(1)


@cli.command()
@click.argument("json_input", required=False)
@click.option(
    "-f",
    "--file",
    "json_file",
    type=click.Path(exists=True),
    help="Minify JSON from file",
)
@click.option(
    "-o",
    "--output",
    type=click.Path(),
    help="Save minified JSON to file",
)
def minify(json_input, json_file, output):
    """Minify JSON (remove all whitespace)."""
    
    # Get JSON source
    if json_file:
        try:
            json_string = Path(json_file).read_text()
        except FileNotFoundError:
            click.echo(click.style(f"❌ File not found: {json_file}", fg="red"), err=True)
            sys.exit(1)
    elif json_input:
        json_string = json_input
    else:
        click.echo(click.style("ℹ️  Reading JSON from stdin... (Ctrl+D to finish)", fg="blue"))
        json_string = sys.stdin.read()
    
    # Validate and parse
    try:
        data = json.loads(json_string)
    except json.JSONDecodeError as e:
        click.echo(click.style(f"❌ Invalid JSON: {e.msg}", fg="red"), err=True)
        sys.exit(1)
    
    # Minify
    minified = json.dumps(data, separators=(",", ":"))
    
    if output:
        Path(output).write_text(minified)
        click.echo(click.style(f"✅ Saved to {output}", fg="green"))
    else:
        click.echo(minified)


if __name__ == "__main__":
    cli()