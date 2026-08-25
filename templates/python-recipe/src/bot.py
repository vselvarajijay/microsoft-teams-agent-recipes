"""Agent logic.

Replace `generate_reply` with a call to your LLM backend (Bedrock on AWS, Azure OpenAI on
Azure, etc.). Keep the cloud/LLM code behind this seam so the Teams plumbing stays portable.
"""

from botbuilder.core import ActivityHandler, TurnContext
from botbuilder.schema import ChannelAccount


class AgentBot(ActivityHandler):
    async def on_message_activity(self, turn_context: TurnContext):
        user_text = turn_context.activity.text or ""
        reply = await self.generate_reply(user_text)
        await turn_context.send_activity(reply)

    async def on_members_added_activity(
        self, members_added: list[ChannelAccount], turn_context: TurnContext
    ):
        for member in members_added:
            if member.id != turn_context.activity.recipient.id:
                await turn_context.send_activity("Hi! I'm your Teams agent. Ask me anything.")

    async def generate_reply(self, user_text: str) -> str:
        # TODO: call your LLM backend here.
        return f"You said: {user_text}"
