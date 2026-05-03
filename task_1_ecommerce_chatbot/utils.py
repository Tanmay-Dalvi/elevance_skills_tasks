import os

def load_initial_data(file_path):
    """Load text data from a file and return as a list of strings."""
    if not os.path.exists(file_path):
        return []
        
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            # Read lines and remove empty lines
            lines = [line.strip() for line in f.readlines() if line.strip()]
        return lines
    except Exception as e:
        print(f"Error loading file {file_path}: {e}")
        return []

def format_retrieved_context(context_chunks):
    """Prettify context chunks for display in UI."""
    if not context_chunks:
        return "No specific context found."
    
    formatted = "### Retrieved Context Chunks:\n"
    for i, chunk in enumerate(context_chunks):
        formatted += f"{i+1}. {chunk}\n"
    return formatted
