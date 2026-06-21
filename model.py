import threading

import ollama
import whisper

import controlcenter

modelvoice = whisper.load_model("turbo")
tools = [
    {
        "type": "function",
        "function": {
            "name": "krun",
            "description": "a function with the abillty to run apps, and search for websites (only do this to open websites/apps )",
            "parameters": {
                "type": "object",
                "properties": {
                    "application": {
                        "type": "string",
                        "description": "the applications/websites name that will searched for.",
                    },
                },
            },
        },
    },
]


def modelcenter():
    with open("instructions.txt", encoding="utf-8") as file:
        instructions = file.read()

    message = modelvoice.transcribe("useraudio.mp3")
    response = ollama.chat(
        model="llama3.2",
        messages=[
            {
                "role": "user",
                "content": f"{message}, also make sure you stick to thsee instructions. {instructions}",
            },
        ],
        tools=tools,
        keep_alive=-1,
    )
    try:
        tool_call = response["message"]["tool_calls"]
        for tool in tool_call:
            if tool["function"]["name"] == "krun":
                app = tool["function"]["arguments"]["application"]
                T_T = threading.Thread(
                    target=controlcenter.appcontrol.krunsearch, args=[app]
                )
                T_T.start()
            elif tool["function"]["name"] == "close_application":
                app = tool["function"]["arguments"]["application"]
                controlcenter.appcontrol.close_app(app, app)

    except KeyError:
        print("Server falled to transfer the data back to the program.")

    finally:
        print(response["message"])
