from pathlib import Path

ROOT =  Path.cwd()  # Get the current working directory as the root of the project
# Directories: Main folders used to organize the application.

DIRECTORIES = {
    "app",              # Main application package; contains backend code.
    "app/agents",       # Contains AI agents and LangGraph workflow logic.
    "app/services",     # Contains reusable services for LLMs, AWS, memory, etc.
    "app/static",       # Stores frontend static files (JavaScript and CSS).
    "app/templates",    # Stores HTML templates rendered by FastAPI.
    "data",             # Stores application data, such as orders and policies.
    "rails",            # Contains NeMo Guardrails configuration files.
}


# Files: Application files and their respective responsibilities.

FILES = [
    ".env",                         # Stores environment variables, API keys and credentials.
    ".gitignore",                   # Specifies files Git should ignore (e.g., .env, .venv).

    "app/agents/workflow.py",       # Defines the multi-agent workflow using LangGraph.

    "app/config.py",                # Manages application settings and environment configuration.
    "app/db.py",                    # Handles PostgreSQL database connections and operations.
    "app/main.py",                  # FastAPI entry point; defines application routes and startup logic.

    "app/services/aws_client.py",   # Initializes and manages AWS service clients (Bedrock).
    "app/services/facts.py",        # Manages customer facts and their storage/retrieval.
    "app/services/guardrails.py",  # Integrates NeMo Guardrails for input/output safety.
    "app/services/llm.py",         # Handles LLM initialization and interaction with language models.
    "app/services/memory.py",      # Manages conversational memory and relevant context retrieval.

    "app/static/app.js",            # Handles frontend interactions and communication with backend APIs.
    "app/static/style.css",         # Defines the visual styling of the frontend interface.

]


def main():
    created_dirs = 0
    created_files = 0
    existing_files = 0

    for relative_dir in DIRECTORIES:
        folder = ROOT / relative_dir
        if not folder.exists():
            folder.mkdir(parents=True, exist_ok=True)
            created_dirs += 1

    for relative_file in FILES:
        file_path = ROOT / relative_file
        file_path.parent.mkdir(parents=True, exist_ok=True)

        if file_path.exists():
            existing_files += 1
            continue

        file_path.touch()
        created_files += 1

    print("\nProject structure created in the CURRENT folder.")
    print(f"Root: {ROOT.resolve()}")
    print(f"New folders: {created_dirs}")
    print(f"New empty files: {created_files}")
    print(f"Existing files left unchanged: {existing_files}")
    print("\nNo extra enterprise_multi_agent folder was created.")
    print("Empty placeholders do not contain the original project code.")
    print("If .env was newly created, add your credentials manually.")


if __name__ == "__main__":
    main()