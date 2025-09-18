# app.py
import os
from flask import Flask, request, Response
from botbuilder.core import BotFrameworkAdapter, BotFrameworkAdapterSettings, TurnContext
from botbuilder.schema import Activity
from run_agent import ask_agent

app = Flask(__name__)

# Bot Framework setup
SETTINGS = BotFrameworkAdapterSettings("", "")  # app_id, password (from Azure Bot resource)
ADAPTER = BotFrameworkAdapter(SETTINGS)

# Handle /api/messages
@app.route("/api/messages", methods=["POST"])
def messages():
    body = request.json
    activity = Activity().deserialize(body)

    async def turn_logic(turn_context: TurnContext):
        if activity.type == "message":
            user_text = activity.text
            reply = ask_agent(user_text)  # call your Azure AI Agent
            await turn_context.send_activity(reply)

    task = ADAPTER.process_activity(activity, "", turn_logic)
    return Response(status=201)

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 3978))
    app.run(host="0.0.0.0", port=port)
