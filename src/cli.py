import typer
from typing import Optional
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.prompt import Prompt, IntPrompt, Confirm
from src.config import DB_PATH, DATE_FORMAT
from src.storage import JSONStorage
from src.service import TodoService
from src.models import TaskStatus

app = typer.Typer(help="Core CLI Todo App")
console = Console()

# Dependency injection setup
storage = JSONStorage(DB_PATH)
service = TodoService(storage)

def interactive_mode():
    """Run the interactive menu loop."""
    console.print("[bold blue]👋 Welcome to Todo App![/bold blue]")
    
    while True:
        console.print("\n[bold]Main Menu[/bold]")
        console.print("1. [green]Add Task[/green]")
        console.print("2. [cyan]List Tasks[/cyan]")
        console.print("3. [yellow]Update Task[/yellow]")
        console.print("4. [red]Delete Task[/red]")
        console.print("5. [magenta]View Task[/magenta]")
        console.print("6. [green]Complete Task[/green]")
        console.print("7. Exit")
        
        choice = Prompt.ask("Select an option", choices=["1", "2", "3", "4", "5", "6", "7"], default="2")
        
        if choice == "1":
            title = Prompt.ask("Task Title")
            desc = Prompt.ask("Description (optional)", default=None)
            try:
                task = service.add_task(title, desc)
                console.print(f"[bold green]✅ Task added:[/bold green] {task.id} [bold]{task.title}[/bold]")
            except Exception as e:
                console.print(f"[bold red]❌ Error:[/bold red] {e}")

        elif choice == "2":
            # List
            list() # Reuse the existing command function logic? 
            # Typer commands inject defaults. Calling list() with no args might fail if it expects typer.Option defaults to be resolved.
            # Python default args work fine. 
            # But let's just call service directly to be safe and clean.
            tasks = service.list_tasks()
            if not tasks:
                console.print("No tasks found.")
            else:
                table = Table(show_header=True, header_style="bold magenta")
                table.add_column("ID", style="dim", width=4)
                table.add_column("Title", min_width=20)
                table.add_column("Status", justify="center")
                table.add_column("Created", justify="right")
                for task in tasks:
                    status_color = "green" if task.status == TaskStatus.DONE else "yellow"
                    table.add_row(
                        str(task.id),
                        task.title,
                        f"[{status_color}]{task.status.value}[/{status_color}]",
                        task.created_at
                    )
                console.print(table)

        elif choice == "3":
            # Update
            task_id = IntPrompt.ask("Task ID to update")
            current = service.get_task(task_id)
            if not current:
                console.print(f"[bold red]❌ Task {task_id} not found.[/bold red]")
                continue
            
            title = Prompt.ask("New Title", default=current.title)
            desc = Prompt.ask("New Description", default=current.description or "")
            
            service.update_task(task_id, title=title, description=desc)
            console.print(f"[bold green]✏️ Task {task_id} updated.[/bold green]")

        elif choice == "4":
            # Delete
            task_id = IntPrompt.ask("Task ID to delete")
            if Confirm.ask(f"Are you sure you want to delete task {task_id}?"):
                if service.delete_task(task_id):
                    console.print(f"[bold green]🗑️ Task {task_id} deleted.[/bold green]")
                else:
                    console.print(f"[bold red]❌ Task {task_id} not found.[/bold red]")

        elif choice == "5":
            # View
            task_id = IntPrompt.ask("Task ID to view")
            task = service.get_task(task_id)
            if task:
                status_color = "green" if task.status == TaskStatus.DONE else "yellow"
                content = f"""
[bold]Title:[/bold] {task.title}
[bold]Status:[/bold] [{status_color}]{task.status.value}[/{status_color}]
[bold]Description:[/bold] {task.description or 'N/A'}
[dim]Created: {task.created_at}[/dim]
[dim]Updated: {task.updated_at}[/dim]
        """
                console.print(Panel(content, title=f"Task {task.id}", expand=False))
            else:
                console.print(f"[bold red]❌ Task {task_id} not found.[/bold red]")

        elif choice == "6":
            # Complete
            task_id = IntPrompt.ask("Task ID to complete")
            task = service.complete_task(task_id)
            if task:
                console.print(f"[bold green]✅ Task {task.id} marked as Done.[/bold green]")
            else:
                console.print(f"[bold red]❌ Task {task_id} not found.[/bold red]")

        elif choice == "7":
            console.print("Bye! 👋")
            break

@app.command()
def add(title: str, description: str = typer.Option(None, "--description", "-d", help="Task description")):
    """Add a new task."""
    try:
        task = service.add_task(title, description)
        console.print(f"[bold green]✅ Task added:[/bold green] {task.id} [bold]{task.title}[/bold]")
    except Exception as e:
        console.print(f"[bold red]❌ Error:[/bold red] {e}")
        raise typer.Exit(code=1)

@app.command()
def list(status: Optional[TaskStatus] = typer.Option(None, "--status", "-s", help="Filter by status")):
    """List tasks."""
    tasks = service.list_tasks(status)
    
    if not tasks:
        console.print("No tasks found.")
        return

    table = Table(show_header=True, header_style="bold magenta")
    table.add_column("ID", style="dim", width=4)
    table.add_column("Title", min_width=20)
    table.add_column("Status", justify="center")
    table.add_column("Created", justify="right")

    for task in tasks:
        status_color = "green" if task.status == TaskStatus.DONE else "yellow"
        table.add_row(
            str(task.id),
            task.title,
            f"[{status_color}]{task.status.value}[/{status_color}]",
            task.created_at # TODO: Format date nicely if needed
        )
    console.print(table)

@app.command()
def complete(task_id: int):
    """Mark a task as complete."""
    task = service.complete_task(task_id)
    if task:
        console.print(f"[bold green]✅ Task {task.id} marked as Done.[/bold green]")
    else:
        console.print(f"[bold red]❌ Task {task_id} not found.[/bold red]")
        raise typer.Exit(code=1)

@app.command()
def delete(task_id: int):
    """Delete a task."""
    success = service.delete_task(task_id)
    if success:
        console.print(f"[bold green]🗑️ Task {task_id} deleted.[/bold green]")
    else:
        console.print(f"[bold red]❌ Task {task_id} not found.[/bold red]")
        raise typer.Exit(code=1)

@app.command()
def update(
    task_id: int, 
    title: str = typer.Option(None, "--title", "-t", help="New title"), 
    description: str = typer.Option(None, "--description", "-d", help="New description")
):
    """Update a task."""
    task = service.update_task(task_id, title, description)
    if task:
        console.print(f"[bold green]✏️ Task {task_id} updated.[/bold green]")
    else:
        console.print(f"[bold red]❌ Task {task_id} not found.[/bold red]")
        raise typer.Exit(code=1)

@app.command()
def view(task_id: int):
    """View task details."""
    task = service.get_task(task_id)
    if task:
        status_color = "green" if task.status == TaskStatus.DONE else "yellow"
        content = f"""
[bold]Title:[/bold] {task.title}
[bold]Status:[/bold] [{status_color}]{task.status.value}[/{status_color}]
[bold]Description:[/bold] {task.description or 'N/A'}
[dim]Created: {task.created_at}[/dim]
[dim]Updated: {task.updated_at}[/dim]
        """
        console.print(Panel(content, title=f"Task {task.id}", expand=False))
    else:
        console.print(f"[bold red]❌ Task {task_id} not found.[/bold red]")
        raise typer.Exit(code=1)

@app.callback(invoke_without_command=True)
def main(ctx: typer.Context):
    """
    Manage your tasks. Runs interactive mode if no command is given.
    """
    if ctx.invoked_subcommand is None:
        interactive_mode()

if __name__ == "__main__":
    app()
