import asyncio
from dotenv import load_dotenv
from droidrun import DroidAgent
from droidrun.config_manager import DroidrunConfig

load_dotenv()

GOAL = """
You are a DroidRun Android automation agent.

ABSOLUTE RULES (IMPORTANT):
- Output ONLY valid Python code.
- Do NOT use markdown.
- Do NOT use ``` or explanations.
- Do NOT include any text outside Python.
- Only use DroidRun actions such as:
  open_app(), click(), wait(), complete()

TASK LOGIC (FOLLOW IN ORDER, DO NOT SKIP STEPS):

1. Open the WhatsApp application.
2. Check the chat list for any unread messages.
3. For each unread message:
   a. Read the message text.
   b. Decide if the message is URGENT or TIME-SENSITIVE.
      A message is urgent if it requires immediate attention
      (examples: ASAP, urgent, immediately, deadline, call now, client waiting).
4. IF an urgent message is found, then STRICTLY perform the following steps IN THIS ORDER:
   a. Open the Clock application.
   b. Open the Timer section of the Clock app.
   c. Set a timer for EXACTLY 30 seconds.
   d. Start the timer.
   e. Wait until the timer rings.
   f. After the timer starts ringing, return to WhatsApp.
5. If no urgent message is found, do nothing.
6. Wait for 60 seconds.
7. Repeat the entire process from step 1.

IMPORTANT:
- Do NOT set multiple timers for the same message.
- Only trigger the timer once per urgent message.
"""

async def main():
    config = DroidrunConfig.from_yaml(
        r"E:\Downloads\sidereal-cassini\sidereal-cassini\config.yaml"
    )

    agent = DroidAgent(
        goal=GOAL,
        config=config,
        timeout=600
    )

    result = await agent.run()
    print("SUCCESS:", result)

if __name__ == "__main__":
    asyncio.run(main())
