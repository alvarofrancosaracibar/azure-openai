# example_chat.py

import json
from rich import print
from rich.console import Console
from rich.panel import Panel
from rich.json import JSON

from chat import chat_completion

console = Console()

if __name__ == "__main__":
    output = chat_completion(
        "You are a helpful assistant.",
        "Give me 3 job applications fovamos a r data scientist following the JSON structure."
    )

    # Convertir a JSON bonito
    formatted_json = json.dumps(output, indent=4, ensure_ascii=False)

    # Mostrar como panel limpio y profesional
    console.print(
        Panel(
            JSON(formatted_json),
            title="[bold cyan]Model Output[/bold cyan]",
            border_style="blue",
            expand=False
        )
    )
