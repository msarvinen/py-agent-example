# Build an AI Agent in Python (from boot.dev)

## Table of Contents
- [Installation](#installation)
- [Usage](#usage)
- [Configuration](#configuration)
- [Contributing](#contributing)
- [License](#license)

## Installation

```bash
git clone https://github.com/msarvinen/py-agent-example
cd py-agent-example
uv venv
source .venv/bin/activate
uv sync
echo "OPENROUTER_API_KEY='your_api_key_here'" > .env
```

## Usage

Provide examples of how to run or use the project, including code snippets or screenshots.

```bash
uv run calculator/main.py "7 - 5"
uv run main.py "what files are in the pkg directory?"
uv run main.py "use run_python_file to run tests.py" --verbose
uv run main.py "use get_file_content to get the contents of lorem.txt" --verbose
uv run main.py "use write_file to create a new README.md file with the contents '# calculator'" --verbose
uv run main.py "use get_files_info to list the files in the working directory" --verbose

uv run main.py "Calculator gives an error. It claims: '3 + 7 * 2' equals 20, should be 17. The bug is in the file 'calculator/pkg/calculator.py' in the 'Calculator' -class. Please fix the bug. Don't create new files except substituting errorneous calculator/pkg/calculator.py with corrections. Use available tools and when used, follow the tool specifig schema"
```

## Configuration

Set your own API-key for OpenRouter, like described in Installation part
