# read resume in a directory
# find resume mentioning __
# create a summary file for resume...
# OpenAI SDK
import json 
import os
from dotenv import load_dotenv

load_dotenv()
from openai import OpenAI
from fs_tools import FileSystem as fs_tools

TOOLS = [
    {
        "type": "function",
        "function": {
            "name": "list_files",
            "description": "List files in a folder",
            "parameters": {
                "type": "object",
                "properties": {
                    "folder": {
                        "type": "string"
                    }
                },
                "required": ["folder"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "read_file",
            "description": "Read a file",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string"
                    }
                },
                "required": ["path"]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "search_keyword",
            "description": "Search keyword inside all files in a folder",
            "parameters": {
                "type": "object",
                "properties": {
                    "folder": {
                        "type": "string"
                    },
                    "keyword": {
                        "type": "string"
                    }
                },
                "required": [
                    "folder",
                    "keyword"
                ]
            }
        }
    },
    {
        "type": "function",
        "function": {
            "name": "write_file",
            "description": "Write text into a file",
            "parameters": {
                "type": "object",
                "properties": {
                    "path": {
                        "type": "string"
                    },
                    "content": {
                        "type": "string"
                    }
                },
                "required": [
                    "path",
                    "content"
                ]
            }
        }
    }
]

AVAILABLE_FUNCTIONS = {
    "list_files": fs_tools.list_files   ,
    "read_file": fs_tools.read_file,
    "search_keyword": fs_tools.search_in_path,
    "write_file": fs_tools.write_file,
}

MODEL_NAME = "openai/gpt-4o-mini"

# client = OpenAI(
#     api_key=os.getenv("OPEN_API_KEY")
    
# )

# USING open router

client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY")
)

def ask_llm(user_prompt):

    response = client.chat.completions.create(

        model=MODEL_NAME,

        messages=[
            {
                "role": "user",
                "content": user_prompt
            }
        ],

        tools=TOOLS,

        tool_choice="auto"
    )

    return response

user_prompt = "Read all resumes in the resumes folder"

response = ask_llm(user_prompt)

message = response.choices[0].message

if message.tool_calls:

    tool_call = message.tool_calls[0]

    name = tool_call.function.name

    args = json.loads(tool_call.function.arguments)

    result = AVAILABLE_FUNCTIONS[name](**args)

    print("Tool Result:")
    print(result)

    final = client.chat.completions.create(

        model=MODEL_NAME,

        messages=[
            {
                "role": "user",
                "content": user_prompt
            },
            message,
            {
                "role": "tool",
                "tool_call_id": tool_call.id,
                "content": json.dumps(result)
            }
        ]
    )

    print(final.choices[0].message.content)

else:

    print(message.content)