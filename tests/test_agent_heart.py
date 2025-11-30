import os
from langchain_openai import ChatOpenAI
from langchain_community.utilities import SQLDatabase
from langchain_community.tools.sql_database.tool import QuerySQLDataBaseTool
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from dotenv import load_dotenv
load_dotenv()  # Load environment variables from .env file
# Set up GitHub AI LLM for database interaction 

# Replace with your actual GitHub token
token = os.environ.get("GITHUB_TOKEN")
endpoint = "https://models.github.ai/inference"
model_name = "openai/gpt-4.1-mini" 

if not token:
    raise ValueError("GITHUB_TOKEN environment variable not set. Please provide a valid token.")

llm = ChatOpenAI(
    model_name=model_name,
    openai_api_key=token,
    openai_api_base=endpoint,
    temperature=0.5,
)

db = SQLDatabase.from_uri("sqlite:///C:\\Users\\Asus\\Documents\\medical agent\\data\\processed\\heart_disease.db")

# Get table info
table_info = db.get_table_info()

# Create prompt for SQL generation
sql_prompt = ChatPromptTemplate.from_messages([
    ("system", f"You are a SQL expert. Given this database schema:\n{table_info}\nGenerate only the SQL query without markdown or explanation."),
    ("human", "{question}")
])

# Create prompt for natural language answer
answer_prompt = ChatPromptTemplate.from_messages([
    ("system", "Given the user's question and the SQL query result, provide a natural language answer in a complete sentence."),
    ("human", "Question: {question}\n\nSQL Result: {result}\n\nProvide a clear answer:")
])

# Create chains
sql_chain = sql_prompt | llm | StrOutputParser()
answer_chain = answer_prompt | llm | StrOutputParser()

# Run the query
question = "What is the average age of patients with heart disease?"

# Generate SQL
sql_query = sql_chain.invoke({"question": question})
sql_query = sql_query.strip().replace("```sql", "").replace("```", "").strip()
print(f"Generated SQL: {sql_query}")

# Execute SQL
result = db.run(sql_query)
print(f"SQL Result: {result}")

# Generate natural language answer
answer = answer_chain.invoke({"question": question, "result": result})

print("\n[Heart Disease DB Query Result]")
print(answer) 