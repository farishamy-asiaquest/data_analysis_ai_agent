# AI Data Analysis Agent

An intelligent data analysis agent powered by LangChain and PostgreSQL. This agent can understand natural language questions about your data, generate SQL queries, and provide insights.

## Features

- 🤖 **Natural Language Queries**: Ask questions in plain English and get answers
- 🔍 **SQL Generation**: Automatically converts natural language to SQL queries
- 📊 **Data Analysis**: Analyzes query results and provides insights
- 💬 **Interactive Mode**: Interactive command-line interface with multiple commands
- 🛠️ **Schema Awareness**: Automatically reads and understands database schema
- 🎯 **Flexible Models**: Supports multiple LLM models via OpenRouter

## Architecture

```
ai_data_analysis/
├── config/
│   ├── __init__.py
│   └── settings.py          # Configuration management with environment variables
├── agents/
│   ├── __init__.py
│   └── sql_agent.py         # Main agent implementation using LangChain
├── .env                     # Environment variables (create from .env.example)
├── .env.example             # Environment variables template
├── .gitignore               # Git ignore rules
├── .python-version          # Python version specification
├── main.py                  # Entry point with CLI interface
├── pyproject.toml           # Project dependencies and metadata
└── README.md                # This file
```

## Dependencies

The project uses the following key dependencies:

- **langchain** (>=1.2.10) - Core LangChain framework
- **langchain-community** (>=0.4.1) - Community-maintained LangChain integrations
- **langchain-openai** (>=0.0.5) - OpenAI LLM integration (used with OpenRouter)
- **psycopg2-binary** (>=2.9.9) - PostgreSQL database adapter
- **python-dotenv** (>=1.0.0) - Environment variable management

All dependencies are managed via `uv` and specified in [`pyproject.toml`](pyproject.toml:1).

## Installation

### Prerequisites

- Python 3.14 or higher
- PostgreSQL database
- OpenRouter API key

### Setup

1. **Clone the repository** (if applicable)

2. **Install dependencies** using uv:

   ```bash
   uv sync
   ```

3. **Configure environment variables**:

   ```bash
   cp .env.example .env
   ```

4. **Edit `.env`** with your configuration:
   ```env
   DATABASE_URL=postgresql://user:password@localhost:5432/your_database
   OPENROUTER_API_KEY=your_openrouter_api_key_here
   MODEL_NAME=openai/gpt-4o-mini  # or any OpenRouter-supported model
   TEMPERATURE=0
   ```

## Usage

### Interactive Mode

Run the agent in interactive mode:

```bash
uv run python main.py
```

### Available Commands

| Command             | Description                    |
| ------------------- | ------------------------------ |
| `/query <question>` | Ask a question about your data |
| `/schema`           | Show database schema           |
| `/tables`           | List all tables                |
| `/sql <query>`      | Execute raw SQL query          |
| `/help`             | Show help message              |
| `/exit`             | Exit the application           |

### Example Queries

```bash
# Ask questions
> /query What are the top 5 products by revenue?

# Analyze trends
> /query Show me the sales trend over the last 6 months

# View schema
> /schema

# List tables
> /tables

# Execute raw SQL
> /sql SELECT * FROM products LIMIT 10
```

### Single Query Mode

Execute a single query from the command line:

```bash
uv run python main.py "What is the average order value?"
```

### Interactive Mode Features

When running in interactive mode, the agent provides:

- **Banner Display**: Shows application name and connection information on startup
- **Connection Info**: Displays the database URL and model being used
- **Command History**: Use arrow keys to navigate previous commands (depends on terminal)
- **Error Handling**: Graceful error messages with suggestions
- **Keyboard Interrupt**: Press Ctrl+C to cancel current query (type `/exit` to quit)
- **Default Query Mode**: Any input without a command prefix is treated as a query

## How It Works

The agent uses LangChain's SQL agent architecture to process natural language queries:

1. **Schema Understanding**: The agent automatically reads your database schema to understand table structures, relationships, and column types
2. **Query Generation**: Using the LLM, it converts natural language questions into appropriate SQL queries
3. **Execution**: Queries are executed safely against your PostgreSQL database
4. **Analysis**: Results are analyzed and formatted into human-readable responses
5. **Iteration**: The agent can refine queries based on results and follow-up questions

### Agent Type

The agent uses LangChain's `openai-tools` agent type, which is optimized for OpenAI-compatible APIs (including OpenRouter). This agent type provides:

- Tool calling capabilities
- Better reasoning about complex queries
- Ability to use multiple tools when needed

### Database Toolkit

The agent is equipped with `SQLDatabaseToolkit`, which provides built-in tools for:

- Querying the database
- Checking schema information
- Running SQL statements
- Validating queries before execution

## Python API

You can also use the agent programmatically:

```python
from agents import SQLDataAnalysisAgent

# Initialize agent (uses settings from .env by default)
agent = SQLDataAnalysisAgent(
    database_url="postgresql://user:password@localhost:5432/your_database",
    model_name="openai/gpt-4",  # or any OpenRouter-supported model
    temperature=0,
    verbose=True
)

# Query the database with natural language
result = agent.query("What are the top 5 products by revenue?")
print(result)

# Get database schema
schema = agent.get_schema()
print(schema)

# List tables
tables = agent.get_table_names()
print(tables)

# Execute raw SQL query
result = agent.execute_sql("SELECT COUNT(*) FROM users")
print(result)

# Chat with the agent (alias for query)
response = agent.chat("Show me the sales trend over the last 6 months")
print(response)
```

### Agent Methods

The [`SQLDataAnalysisAgent`](agents/sql_agent.py:11) class provides the following methods:

| Method              | Parameters                                             | Description                                                |
| ------------------- | ------------------------------------------------------ | ---------------------------------------------------------- |
| `__init__()`        | `database_url`, `model_name`, `temperature`, `verbose` | Initialize the agent with optional configuration overrides |
| `query()`           | `question: str`                                        | Process a natural language question and return the answer  |
| `execute_sql()`     | `sql_query: str`                                       | Execute a raw SQL query and return results                 |
| `get_schema()`      | None                                                   | Get the complete database schema as a string               |
| `get_table_names()` | None                                                   | Get a list of all table names in the database              |
| `chat()`            | `message: str`                                         | Alias for `query()` - supports follow-up questions         |

## Configuration

### Environment Variables

| Variable              | Description                  | Default                        |
| --------------------- | ---------------------------- | ------------------------------ |
| `OPENROUTER_API_KEY`  | OpenRouter API key           | -                              |
| `OPENROUTER_BASE_URL` | OpenRouter API base URL      | `https://openrouter.ai/api/v1` |
| `DATABASE_URL`        | PostgreSQL connection string | -                              |
| `MODEL_NAME`          | LLM model to use             | `openai/gpt-5-nano`            |
| `TEMPERATURE`         | LLM temperature              | `0`                            |
| `MAX_RESULTS`         | Maximum query results        | `100`                          |
| `VERBOSE`             | Verbose output               | `true`                         |

### Settings Class

The [`Settings`](config/settings.py:11) class provides configuration management:

| Method                        | Description                                                       |
| ----------------------------- | ----------------------------------------------------------------- |
| `Settings.validate()`         | Validates that required settings (OPENROUTER_API_KEY) are present |
| `Settings.get_database_url()` | Returns the database connection URL                               |
| `Settings.get_model_config()` | Returns a dictionary with model configuration                     |

### Using OpenRouter

OpenRouter provides access to multiple LLM providers through a single API. Popular model options include:

- `openai/gpt-4` - GPT-4 via OpenRouter
- `openai/gpt-4o` - GPT-4o via OpenRouter
- `openai/gpt-4o-mini` - GPT-4o Mini via OpenRouter
- `openai/gpt-3.5-turbo` - GPT-3.5 Turbo via OpenRouter
- `anthropic/claude-3-opus` - Claude 3 Opus
- `anthropic/claude-3-sonnet` - Claude 3 Sonnet
- `anthropic/claude-3.5-sonnet` - Claude 3.5 Sonnet
- `google/gemini-pro-1.5` - Google Gemini Pro 1.5
- `meta-llama/llama-3.1-70b-instruct` - Llama 3.1 70B
- `meta-llama/llama-3.1-405b-instruct` - Llama 3.1 405B

For a complete list of available models, visit [OpenRouter's models page](https://openrouter.ai/models).

### Environment File Template

The [`.env.example`](.env.example:1) file contains a template for configuration:

```env
# Database Configuration
DATABASE_URL=postgresql://user:password@localhost:5432/your_database

# OpenRouter API Configuration
OPENROUTER_API_KEY=your_openrouter_api_key_here
OPENROUTER_BASE_URL=https://openrouter.ai/api/v1

# Model Configuration
MODEL_NAME=openai/gpt-5-nano
TEMPERATURE=0

# Agent Configuration
MAX_RESULTS=100
VERBOSE=true
```

## Database Requirements

The agent works with any PostgreSQL database. It automatically:

- Reads the database schema
- Understands table structures
- Generates appropriate SQL queries
- Analyzes query results

For best results, ensure your database has:

- Properly indexed tables
- Descriptive column names
- Appropriate data types
- Foreign key relationships

## Development

### Project Structure

- **[`config/settings.py`](config/settings.py:1)**: Configuration management with environment variable support
- **[`agents/sql_agent.py`](agents/sql_agent.py:1)**: Main agent implementation using LangChain's `create_sql_agent`
- **[`main.py`](main.py:1)**: Interactive CLI with command parsing and single-query mode

### Technical Details

The agent uses:

- **LangChain's `create_sql_agent`** with `openai-tools` agent type
- **`SQLDatabaseToolkit`** from `langchain_community` for database interaction
- **`ChatOpenAI`** from `langchain_openai` for LLM communication
- **OpenRouter API** for flexible model access

## Troubleshooting

### Connection Issues

If you can't connect to the database:

1. Verify `DATABASE_URL` is correct in your `.env` file
2. Ensure PostgreSQL is running and accessible
3. Check network connectivity and firewall settings
4. Verify database credentials and permissions

### API Key Issues

If you get API key errors:

1. Verify `OPENROUTER_API_KEY` is set in your `.env` file
2. Check the key is valid and active
3. Ensure you have API credits on OpenRouter
4. Verify the model name is correct and available on OpenRouter

### Query Errors

If queries fail:

1. Check the database schema with `/schema` command
2. Verify table and column names match your database
3. Review the error message for specific details
4. Try simpler queries first to isolate the issue

### Agent Not Responding

If the agent doesn't respond:

1. Check that `VERBOSE=true` is set in `.env` to see detailed logs
2. Verify the LLM model is available on OpenRouter
3. Check your OpenRouter API quota and rate limits
4. Ensure the database connection is stable

### Configuration Validation

The application validates settings on startup. If validation fails, you'll see an error message like:

```
Configuration Error: OPENROUTER_API_KEY is required

Please ensure you have set up your .env file with:
  - DATABASE_URL
  - OPENROUTER_API_KEY
```

Ensure your `.env` file is properly configured before running the application.

### Application Startup

When you run the application, the following initialization sequence occurs:

1. **Settings Validation**: Validates that required environment variables are set
2. **Agent Initialization**: Creates the SQLDataAnalysisAgent instance
3. **Database Connection**: Establishes connection to PostgreSQL
4. **LLM Configuration**: Sets up ChatOpenAI with OpenRouter
5. **Toolkit Creation**: Initializes SQLDatabaseToolkit
6. **Agent Creation**: Creates the LangChain SQL agent with `openai-tools` type

If any step fails, the application will display an error message and exit.

## Best Practices

1. **Start Simple**: Begin with basic queries before attempting complex analyses
2. **Be Specific**: More specific questions yield better SQL generation and results
3. **Review Generated SQL**: The agent shows its reasoning - review the SQL it generates
4. **Limit Results**: Use LIMIT clauses when working with large datasets
5. **Use Schema Commands**: Check `/schema` and `/tables` to understand your database structure
6. **Index Tables**: Ensure proper indexing for better query performance
7. **Choose Appropriate Models**: Use smaller/faster models for simple queries, larger models for complex analysis
8. **Set Temperature to 0**: For consistent SQL generation, keep temperature at 0 (default)

## Future Enhancements

Potential improvements for the project:

- **Visualization Support**: Add data visualization capabilities using matplotlib or plotly
- **Query History**: Store and retrieve previous queries for analysis
- **Export Results**: Add options to export query results to CSV, JSON, or Excel
- **Multi-Database Support**: Extend support to other databases (MySQL, SQLite, etc.)
- **Query Optimization**: Add query analysis and optimization suggestions
- **Natural Language Explanations**: Provide detailed explanations of generated SQL queries
- **Batch Processing**: Support for processing multiple queries in sequence
- **Caching**: Implement result caching for frequently asked questions
- **Authentication**: Add user authentication and authorization
- **Web Interface**: Create a web-based UI for easier interaction

## License

This project is provided as-is for educational and commercial use.

## Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## Changelog

Latest codebase updates:

- SQLDataAnalysisAgent leverages LangChain's SQLDatabaseToolkit and OpenRouter integration.
- Added programmatic usage example for constructing and querying the agent via Python API.
- Documentation updated to reflect OpenRouter and model usage, environment variables, and configuration notes.

## Support

For issues or questions, please open an issue on the project repository.
