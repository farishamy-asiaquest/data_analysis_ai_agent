"""
AI Data Analysis Agent - Main Entry Point

This script provides an interactive command-line interface for the
AI-powered data analysis agent using LangChain and PostgreSQL.
"""

import sys
from agents import SQLDataAnalysisAgent
from config.settings import Settings


def print_banner():
    """Print the application banner."""
    banner = """
╔════════════════════════════════════════════════════════════╗
║                                                            ║
║        AI Data Analysis Agent                              ║
║        Powered by LangChain & PostgreSQL                   ║
║                                                            ║
╚════════════════════════════════════════════════════════════╝
    """
    print(banner)


def print_help():
    """Print help information."""
    help_text = """
Available Commands:
------------------
/query <question>    - Ask a question about your data
/schema              - Show database schema
/tables              - List all tables
/sql <query>         - Execute raw SQL query
/help                - Show this help message
/exit                - Exit the application

Examples:
--------
/query Show me the sales trend over the last 6 months
/schema
/tables
/sql SELECT * FROM products LIMIT 10
"""
    print(help_text)


def interactive_mode(agent: SQLDataAnalysisAgent):
    """
    Run the agent in interactive mode.
    
    Args:
        agent: SQLDataAnalysisAgent instance
    """
    print_banner()
    print(f"\nConnected to database: {agent.database_url}")
    print(f"Using model: {agent.model_name}")
    print(f"\nType /help for available commands or /exit to quit.\n")
    
    while True:
        try:
            # Get user input
            user_input = input("\n> ").strip()
            
            if not user_input:
                continue
            
            # Handle commands
            if user_input.lower() == "/exit":
                print("\nGoodbye!")
                break
            
            elif user_input.lower() == "/help":
                print_help()
            
            elif user_input.lower() == "/schema":
                print("\nDatabase Schema:")
                print("=" * 50)
                print(agent.get_schema())
            
            elif user_input.lower() == "/tables":
                tables = agent.get_table_names()
                print("\nAvailable Tables:")
                print("=" * 50)
                for table in tables:
                    print(f"  - {table}")
            
            elif user_input.lower().startswith("/query "):
                question = user_input[7:].strip()
                if question:
                    print(f"\nQuery: {question}")
                    print("-" * 50)
                    result = agent.query(question)
                    print(result)
            
            elif user_input.lower().startswith("/sql "):
                query = user_input[5:].strip()
                if query:
                    print(f"\nExecuting SQL: {query}")
                    print("-" * 50)
                    result = agent.execute_sql(query)
                    print(result)
            
            else:
                # Default to query mode
                print(f"\nQuery: {user_input}")
                print("-" * 50)
                result = agent.query(user_input)
                print(result)
        
        except KeyboardInterrupt:
            print("\n\nInterrupted. Type /exit to quit.")
        
        except Exception as e:
            print(f"\nError: {e}")


def main():
    """Main entry point for the application."""
    try:
        # Validate settings
        Settings.validate()
        
        # Initialize agent
        print("Initializing AI Data Analysis Agent...")
        agent = SQLDataAnalysisAgent()
        
        # Check for command line arguments
        if len(sys.argv) > 1:
            # Single query mode
            query = " ".join(sys.argv[1:])
            result = agent.query(query)
            print(result)
        else:
            # Interactive mode
            interactive_mode(agent)
    
    except ValueError as e:
        print(f"Configuration Error: {e}")
        print("\nPlease ensure you have set up your .env file with:")
        print("  - DATABASE_URL")
        print("  - OPENROUTER_API_KEY")
        sys.exit(1)
    
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
