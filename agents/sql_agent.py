"""SQL Data Analysis Agent implementation."""

from typing import Optional
from langchain_openai import ChatOpenAI
from langchain_community.agent_toolkits import create_sql_agent, SQLDatabaseToolkit
from langchain_community.utilities import SQLDatabase
from config.settings import Settings


class SQLDataAnalysisAgent:
    """
    AI agent for data analysis using SQL and LangChain.
    
    This agent can:
    - Understand natural language questions about data
    - Generate and execute SQL queries
    - Analyze query results
    - Generate visualizations
    - Provide insights and explanations
    """
    
    def __init__(
        self,
        database_url: Optional[str] = None,
        model_name: Optional[str] = None,
        temperature: Optional[float] = None,
        verbose: Optional[bool] = None
    ):
        """
        Initialize the SQL Data Analysis Agent.
        
        Args:
            database_url: Database connection URL
            model_name: Name of the LLM model to use
            temperature: Temperature for LLM generation
            verbose: Whether to print verbose output
        """
        # Use settings if not provided
        self.database_url = database_url or Settings.get_database_url()
        self.model_name = model_name or Settings.MODEL_NAME
        self.temperature = temperature if temperature is not None else Settings.TEMPERATURE
        self.verbose = verbose if verbose is not None else Settings.VERBOSE
        
        # Initialize database connection
        self.db = SQLDatabase.from_uri(self.database_url)
        
        # Initialize LLM with OpenRouter configuration
        self.llm = ChatOpenAI(
            model=Settings.MODEL_NAME,
            temperature=self.temperature,
            base_url=Settings.OPENROUTER_BASE_URL,
            api_key=Settings.OPENROUTER_API_KEY
        )
        
        # Create toolkit
        self.toolkit = SQLDatabaseToolkit(db=self.db, llm=self.llm)
        
        # Create agent
        self.agent = create_sql_agent(
            llm=self.llm,
            toolkit=self.toolkit,
            verbose=self.verbose,
            agent_type="openai-tools"
        )
    
    def query(self, question: str) -> str:
        """
        Query the database with a natural language question.
        
        Args:
            question: Natural language question about the data
        
        Returns:
            Answer to the question
        """
        try:
            result = self.agent.invoke(question)
            return result["output"]
        except Exception as e:
            return f"Error processing query: {e}"
    
    def get_schema(self) -> str:
        """
        Get the database schema information.
        
        Returns:
            Schema information as string
        """
        return self.db.get_table_info()
    
    def get_table_names(self) -> list[str]:
        """
        Get list of table names in the database.
        
        Returns:
            List of table names
        """
        return list(self.db.get_usable_table_names())
    
    def execute_sql(self, sql_query: str) -> str:
        """
        Execute a raw SQL query.
        
        Args:
            sql_query: SQL query string
        
        Returns:
            Query results as string
        """
        try:
            result = self.db.run(sql_query)
            return result
        except Exception as e:
            return f"Error executing SQL: {e}"
    
    def chat(self, message: str) -> str:
        """
        Chat with the agent (supports follow-up questions).
        
        Args:
            message: User message
        
        Returns:
            Agent response
        """
        return self.query(message)
