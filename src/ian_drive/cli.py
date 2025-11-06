"""Console script for ian_drive."""

import typer
from rich.console import Console

from ian_drive import utils

app = typer.Typer()
console = Console()


@app.command()
def main():
    """Console script for ian_drive."""
    console.print("Replace this message by putting your code into "
               "ian_drive.cli.main")
    console.print("See Typer documentation at https://typer.tiangolo.com/")
    utils.do_something_useful()


if __name__ == "__main__":
    app()
