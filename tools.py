import os
from dotenv import load_dotenv
from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_core.tools import tool

load_dotenv()

# Web Search Tool
# k=3 means it will return the top 3 most relevant web results.
search_tool = TavilySearchResults(k=3)


# Calculator Tool
@tool
def calculator(expression: str) -> str:
    """Evaluates a math expression. Use this for any calculations.
    
    Args:
        expression: A math expression like '2 + 2' or '100 * 5 / 2'
    """
    try:
        result = eval(expression)
        return f"Result: {result}"
    except Exception as e:
        return f"Error: {str(e)}"


# File Reader Tool
@tool
def read_file(file_path: str) -> str:
    """Read the contents of a file. Use this to read text files, code, documents, etc.
    
    Args:
        file_path: The path to the file to read (can be relative or absolute)
    """
    try:
        # Expand user home directory if needed
        file_path = os.path.expanduser(file_path)
        
        if not os.path.exists(file_path):
            return f"Error: File not found: {file_path}"
        
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        
        # Limit output for very large files
        if len(content) > 10000:
            return f"File content (truncated to 10000 chars):\n{content[:10000]}\n\n... [truncated]"
        
        return f"File content:\n{content}"
    except Exception as e:
        return f"Error reading file: {str(e)}"


# File Writer Tool
@tool
def write_file(file_path: str, content: str) -> str:
    """Write content to a file. Creates the file if it doesn't exist, overwrites if it does.
    
    Args:
        file_path: The path to the file to write
        content: The content to write to the file
    """
    try:
        # Expand user home directory if needed
        file_path = os.path.expanduser(file_path)
        
        # Create directory if it doesn't exist
        directory = os.path.dirname(file_path)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)
        
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        
        return f"Successfully wrote to file: {file_path}"
    except Exception as e:
        return f"Error writing file: {str(e)}"


# Email Tool
@tool
def send_email(to_email: str, subject: str, body: str) -> str:
    """Send an email to someone. Use this when the user asks to send an email.
    
    Args:
        to_email: The recipient's email address
        subject: The email subject line
        body: The email body content
    """
    import smtplib
    from email.mime.text import MIMEText
    from email.mime.multipart import MIMEMultipart
    
    try:
        # Get email credentials from environment
        sender_email = os.environ.get("EMAIL_ADDRESS")
        app_password = os.environ.get("EMAIL_APP_PASSWORD")
        
        if not sender_email or not app_password or "your_" in sender_email:
            return "Error: Email not configured. Please set EMAIL_ADDRESS and EMAIL_APP_PASSWORD in .env file."
        
        # Create message
        msg = MIMEMultipart()
        msg['From'] = sender_email
        msg['To'] = to_email
        msg['Subject'] = subject
        msg.attach(MIMEText(body, 'plain'))
        
        # Send email via Gmail SMTP
        with smtplib.SMTP('smtp.gmail.com', 587) as server:
            server.starttls()
            server.login(sender_email, app_password)
            server.send_message(msg)
        
        return f"Email sent successfully to {to_email}!"
    except Exception as e:
        return f"Error sending email: {str(e)}"


# Image Generator Tool (Pollinations AI - Free, No API Key)
@tool
def generate_image(prompt: str) -> str:
    """Generate an image from a text description. Use this when the user asks to create or generate an image.
    
    Args:
        prompt: A description of the image to generate
    """
    import requests
    import urllib.parse
    import time
    
    try:
        # Use Pollinations AI (free, no API key needed)
        encoded_prompt = urllib.parse.quote(prompt)
        url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=1024&height=1024&nologo=true"
        
        # Add headers to avoid 403
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        print(f"🎨 Generating image: {prompt}...")
        response = requests.get(url, headers=headers, timeout=60)
        response.raise_for_status()
        
        # Auto-generate filename
        filename = f"image_{int(time.time())}.png"
        save_path = os.path.join("E:/agent-orchest", filename)
        with open(save_path, 'wb') as f:
            f.write(response.content)
        
        return f"Image generated and saved to: {save_path}"
    except Exception as e:
        return f"Error generating image: {str(e)}"


# Basic tools (for all modes)
basic_tools = [search_tool, calculator]

# Advanced tools (for Assistant mode only)
assistant_tools = [search_tool, calculator, read_file, write_file, send_email, generate_image]

# Default export
tools = basic_tools