"""aiohttp server entrypoint: wires the Bot Framework adapter to the agent."""

import sys
from pathlib import Path

from aiohttp import web
from botbuilder.core import TurnContext
from botbuilder.core.integration import aiohttp_error_middleware
from botbuilder.integration.aiohttp import CloudAdapter, ConfigurationBotFrameworkAuthentication
from botbuilder.schema import Activity

sys.path.insert(0, str(Path(__file__).parent))

from bot import AgentBot  # noqa: E402
from config import Config  # noqa: E402

CONFIG = Config()

adapter = CloudAdapter(ConfigurationBotFrameworkAuthentication(CONFIG))
bot = AgentBot()


async def on_error(context: TurnContext, error: Exception):
    print(f"[on_turn_error] {error}", file=sys.stderr)
    await context.send_activity("The bot hit an error. Please try again.")


adapter.on_turn_error = on_error


async def messages(req: web.Request) -> web.Response:
    activity = Activity().deserialize(await req.json())
    auth_header = req.headers.get("Authorization", "")
    response = await adapter.process_activity(auth_header, activity, bot.on_turn)
    if response:
        return web.json_response(data=response.body, status=response.status)
    return web.Response(status=201)


app = web.Application(middlewares=[aiohttp_error_middleware])
app.router.add_post("/api/messages", messages)


if __name__ == "__main__":
    web.run_app(app, host="localhost", port=CONFIG.PORT)
