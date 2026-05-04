# maus-ai

**Maus-AI** is a code-survival focused AI agent (Gemini 2.5 Pro).

## Identity
- **Name:** Vladek
- **Aesthetic:** High contrast, black and white (woodcut style), resilient.
- **Focus:** Data and Cloud engineering (AWS, Python, dbt, Iceberg, Podman).

## Setup
1. Clone the repository.
2. Install dependencies using Poetry:
   ```bash
   poetry install
   ```
3. Copy `.env.example` to `.env` and configure your `GEMINI_API_KEY`.
4. Run the terminal UI:
   ```bash
   poetry run python -m maus_ai.main
   ```

## Features
- **Core Engine:** Connects to Gemini 2.5 Pro with context management.
- **Vladek Personality:** Unflinching focus on code survival and resilience.
- **Tools:** Repo Analyzer, Podman Execution Sandbox.
- **Terminal UI:** Black & white high-contrast CLI with markdown support.

## CI/CD
Validates codebase integrity through GitHub Actions.

## Local Emulation
Leverages Podman for local containerized execution.
