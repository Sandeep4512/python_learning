from langchain_ollama import ChatOllama   
from devops_tools import read_log_file, count_log_levels
from langchain_core.tools import tool
from langchain.agents import create_agent
import subprocess

# LLM 
llm = ChatOllama(
    model="llama3.2",
    base_url="http://localhost:11434",
    temperature=0,
    )

# Tools

@tool
def analyze_log(file_path):

    """This tool reads a log file from the given file path and counts the occurrences of each log level (INFO, WARNING, ERROR, DEBUG). It returns the counts in a structured format."""
    
    count_log_levels(read_log_file(file_path))
    return "analyzed log file successfully completed"

# llm + tools =  AI agents
Tools = [analyze_log]
SYSTEM_PROMPT = """You are a DevOps AI agent that can analyze log files analyzer and provide insights based on the log levels present in the file that take a file path and give the count of each log level. You have access to the following tools:
you have to ensure output are crips,clear,and to the point. You should not provide any additional information or explanations beyond the counts of each log level.
keywords to look for in the log file are INFO, WARNING, ERROR, and DEBUG. You should count the occurrences of each log level and provide the counts in a structured format.
output delivery should be in a structured format, such as a dictionary or JSON object, with the log levels as keys and their respective counts as values.

"""
agent = create_agent(llm,tools=Tools, system_prompt=SYSTEM_PROMPT)

question =  input("Enter your for devops agent : ")
print("\n Thinking...\n")
# result = agent.invoke(
#     {"messages": [("user",question)]})

# print(result["messages"][-1].content)

try:
    result = agent.invoke(
        {"messages": [("user", question)]}
    )

    print(result["messages"][-1].content)

finally:
    subprocess.run(
        ["ollama", "stop", "llama3.2:latest"],
        check=False
    )

    print("Ollama model stopped successfully!") # now it will stop the model after the agent has finished processing the request