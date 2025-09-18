# run_agent.py
from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential
from azure.ai.agents.models import ListSortOrder

project = AIProjectClient(
    credential=DefaultAzureCredential(),
    endpoint="https://collaboagents.services.ai.azure.com/api/projects/TeamBuddy"
)

agent = project.agents.get_agent("asst_WoYraIaJ3QxnpnsV65i3YXzm")

def ask_agent(user_input: str) -> str:
    """Send a message to the Azure AI Agent and return its reply."""

    thread = project.agents.threads.create()
    project.agents.messages.create(
        thread_id=thread.id,
        role="user",
        content=user_input
    )

    run = project.agents.runs.create_and_process(
        thread_id=thread.id,
        agent_id=agent.id
    )

    if run.status == "failed":
        return f"Agent failed: {run.last_error}"

    messages = project.agents.messages.list(
        thread_id=thread.id,
        order=ListSortOrder.ASCENDING
    )

    # Return last assistant reply
    for message in messages[::-1]:
        if message.role == "assistant" and message.text_messages:
            return message.text_messages[-1].text.value

    return "No response from agent."
