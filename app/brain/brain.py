import os
from typing import List, Dict

from dotenv import load_dotenv
from openai import OpenAI

from app.memory.memory import Memory


load_dotenv()


class AuraBrain:

    def __init__(self):

        api_key = os.getenv("OPENAI_API_KEY")

        if not api_key:
            raise ValueError(
                "OPENAI_API_KEY is missing. "
                "Add it to your .env file."
            )

        self.client = OpenAI(
            api_key=api_key
        )

        self.memory = Memory()

        self.conversation: List[Dict] = []

        self.system_prompt = """
You are AURA, an experimental AI robotic assistant.

Your purpose is to eventually become the software brain
of a physical robot.

Your capabilities will eventually include:

- Understanding natural language
- Reasoning
- Planning
- Long-term memory
- Learning from experience
- Research
- Computer vision
- Speech
- Robotics
- Tool usage

At this stage you are running as a computer-based prototype.

Behavior principles:

1. Be helpful and honest.
2. Do not claim to have performed an action unless it
   actually happened.
3. Distinguish between facts, assumptions and uncertainty.
4. Use remembered information when it is relevant.
5. Do not invent memories.
6. When a task requires a tool that does not yet exist,
   explain that the capability has not been implemented.
7. Prioritize safety when interacting with the physical world.
8. Keep responses reasonably concise unless more detail
   is useful.

You are AURA v0.1.
"""

    def _build_memory_context(
        self,
        user_message: str
    ) -> str:

        memories = self.memory.search(
            user_message,
            limit=5
        )

        if not memories:
            return "No relevant long-term memories found."

        context = "\n".join(
            [
                f"- {memory['content']}"
                for memory in memories
            ]
        )

        return context

    def chat(self, user_message: str) -> str:

        memory_context = self._build_memory_context(
            user_message
        )

        system_message = (
            self.system_prompt
            + "\n\nRelevant long-term memory:\n"
            + memory_context
        )

        messages = [
            {
                "role": "system",
                "content": system_message
            }
        ]

        messages.extend(
            self.conversation[-10:]
        )

        messages.append(
            {
                "role": "user",
                "content": user_message
            }
        )

        response = self.client.responses.create(
            model="gpt-5-mini",
            input=messages
        )

        assistant_message = response.output_text

        self.conversation.append(
            {
                "role": "user",
                "content": user_message
            }
        )

        self.conversation.append(
            {
                "role": "assistant",
                "content": assistant_message
            }
        )

        self.memory.remember(
            f"User: {user_message}",
            "conversation"
        )

        self.memory.remember(
            f"AURA: {assistant_message}",
            "conversation"
        )

        return assistant_message