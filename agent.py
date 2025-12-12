from langchain_ollama import ChatOllama
from langchain_core.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage
from tools import get_current_time, open_path, create_file, get_system_info, answer_general_question

# Initialize the LLM
llm = ChatOllama(model="mistral:7b")

# Define tools for the agent
@tool
def time_tool():
    """Returns the current time."""
    return get_current_time()

@tool
def open_path_tool(path: str):
    """Opens a file or folder path."""
    return open_path(path)

@tool
def create_file_tool(filename: str, content: str):
    """Creates a text file with the given content."""
    return create_file(filename, content)

@tool
def system_info_tool():
    """Returns information about the system (RAM, CPU, OS, etc.)."""
    return get_system_info()

@tool
def answer_general_question_tool(question: str):
    """
    Use this tool for general knowledge questions (e.g., 'Who is the president?', 'What is 2+2?').
    Do NOT use this for time, files, or system info.
    """
    return answer_general_question(question)

tools = [time_tool, open_path_tool, create_file_tool, system_info_tool, answer_general_question_tool]

# Bind tools to the LLM
llm_with_tools = llm.bind_tools(tools)

# Global chat history
chat_history = []

def run_agent(user_input: str):
    """Run the agent with user input and memory."""
    global chat_history
    
    # Initialize system message if history is empty
    if not chat_history:
        chat_history.append(
            SystemMessage(content="You are a smart personal assistant. Priority 1: If the user asks for TIME, FILES (open/create), or SYSTEM INFO, you MUST use the provided tools. Priority 2: If the user asks a general knowledge question (e.g. 'Who is X?'), use 'answer_general_question_tool'. Priority 3: For everything else, answer normally. DO NOT output Python code to call tools, use the proper tool calling format.")
        )
    
    # Add user input to history
    chat_history.append(HumanMessage(content=user_input))
    
    # Invoke model with full history
    # Note: We pass a copy or reference depending on how we want to handle tool outputs. 
    # Here we append tool outputs directly to chat_history to maintain context.
    
    # First call to getting tool calls
    ai_msg = llm_with_tools.invoke(chat_history)
    chat_history.append(ai_msg)
    
    # Check if tools are called structurally
    if ai_msg.tool_calls:
        for tool_call in ai_msg.tool_calls:
            selected_tool = {"time_tool": time_tool, "open_path_tool": open_path_tool, "create_file_tool": create_file_tool, "system_info_tool": system_info_tool, "answer_general_question_tool": answer_general_question_tool}[tool_call["name"].lower()]
            try:
                tool_output = selected_tool.invoke(tool_call["args"])
            except Exception as e:
                tool_output = f"Error executing tool: {e}"
            
            # Special handling for general questions: If the tool returns a query, let the LLM answer it
            if "INTERNAL_KNOWLEDGE_QUERY:" in str(tool_output):
                chat_history.append(HumanMessage(content=f"The user asked a general question: {tool_output}. Please answer it concisely."))
            else:
                chat_history.append(HumanMessage(content=str(tool_output)))
            
        final_response = llm_with_tools.invoke(chat_history)
        chat_history.append(final_response) # Remember final answer
        return final_response.content
    
    # Fallback: Check if the model output the tool name in text with improvements
    content = ai_msg.content.lower().strip()
    
    tool_result = None
    
    # Simple regex-like parsing for common issues
    if "time_tool" in content:
        tool_result = str(time_tool.invoke({}))
    elif "system_info_tool" in content:
        tool_result = str(system_info_tool.invoke({}))
    elif "answer_general_question_tool" in content:
        # Extract the question - simple heuristic
        try:
            start = content.find("('")
            if start == -1: start = content.find('("')
            
            if start != -1:
                end = content.find("')", start)
                if end == -1: end = content.find('")', start)
                
                if end != -1:
                    question = content[start+2:end]
                    # Direct bypass to answer logic to avoid double tool call confusion
                    tool_result = f"The user asked: {question}. Please answer it using your internal knowledge."
        except:
            pass
        
        if not tool_result:
            return "I can answer that. Please ask me again."
        
    elif "open_path_tool" in content:
        try:
            start = content.find("('")
            if start == -1: start = content.find('("')
            
            if start != -1:
                end = content.find("')", start)
                if end == -1: end = content.find('")', start)
                
                if end != -1:
                    path = content[start+2:end]
                    tool_result = str(open_path_tool.invoke({"path": path}))
        except:
            pass
    elif "create_file_tool" in content:
        try:
            # Attempt to extract filename and content
            # This is tricky with text parsing, but we try a best effort
            args_start = content.find("(")
            args_end = content.rfind(")")
            if args_start != -1 and args_end != -1:
                args_str = content[args_start+1:args_end]
                # Split by comma handling quotes is hard without regex or ast
                # Fallback: assume comma separation
                parts = args_str.split(",", 1)
                if len(parts) >= 2:
                    filename = parts[0].strip().strip("'").strip('"')
                    file_content = parts[1].strip().strip("'").strip('"')
                    tool_result = str(create_file_tool.invoke({"filename": filename, "content": file_content}))
        except:
            pass
            
    if tool_result:
        chat_history.append(HumanMessage(content=tool_result))
        # Optional: Ask LLM to summarize/confirm based on tool output? 
        # For now, just return the tool output directly as it's often the answer (except for Q&A query)
        if "INTERNAL_KNOWLEDGE_QUERY:" in tool_result:
             # Need one more hop for Q&A
             final_response = llm_with_tools.invoke(chat_history)
             chat_history.append(final_response)
             return final_response.content
        return tool_result

    return ai_msg.content

