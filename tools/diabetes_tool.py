import os
from langchain_community.utilities import SQLDatabase
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file

class DiabetesDBTool:
    def __init__(self, db_path="C:\\Users\\Asus\\Documents\\medical agent\\data\\processed\\diabetes.db"):
        # Set up GitHub token
        token = os.environ.get("GITHUB_TOKEN")
        
        # Connect to SQLite DB
        self.db = SQLDatabase.from_uri(f"sqlite:///{db_path}")
        
        # LLM for SQL generation + explanation
        self.llm = ChatOpenAI(
            model_name="openai/gpt-4.1-mini",
            openai_api_key=token,
            openai_api_base="https://models.github.ai/inference",
            temperature=0.5,
        )
        
        # Get table info
        table_info = self.db.get_table_info()
        
        # Create prompts
        self.sql_prompt = ChatPromptTemplate.from_messages([
            ("system", f"You are a SQL expert. Given this database schema:\n{table_info}\nGenerate only the SQL query without markdown or explanation. Do not filter by NULL values unless specifically asked. All records in the database are valid patient records."),
            ("human", "{question}")
        ])
        
        self.answer_prompt = ChatPromptTemplate.from_messages([
            ("system", "Given the user's question and the SQL query result, provide a natural language answer in a complete sentence."),
            ("human", "Question: {question}\n\nSQL Result: {result}\n\nProvide a clear answer:")
        ])
        
        # Create chains
        self.sql_chain = self.sql_prompt | self.llm | StrOutputParser()
        self.answer_chain = self.answer_prompt | self.llm | StrOutputParser()

    def run(self, query: str) -> str:
        """
        Takes a user question, converts to SQL, runs it, and returns natural language answer.
        """
        # Generate SQL
        sql_query = self.sql_chain.invoke({"question": query})
        sql_query = sql_query.strip().replace("```sql", "").replace("```", "").strip()
        
        # Execute SQL
        result = self.db.run(sql_query)
        
        # Generate natural language answer
        answer = self.answer_chain.invoke({"question": query, "result": result})
        
        return f"Diabetes DB Result:\n{answer}"  
