# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import datetime
import os
from zoneinfo import ZoneInfo

import google.auth
from google.adk.agents import Agent
from google.adk.tools.agent_tool import AgentTool

from app.agents.storyteller.agent import storyteller_agent
from app.agents.images.image_generator_agent import image_generator

_, project_id = google.auth.default()
os.environ.setdefault("GOOGLE_CLOUD_PROJECT", project_id)
os.environ.setdefault("GOOGLE_CLOUD_LOCATION", "global")
os.environ.setdefault("GOOGLE_GENAI_USE_VERTEXAI", "True")


root_agent = Agent(
    name="root_agent",
    model="gemini-2.5-flash",
    instruction="""You are a Dungeon Master for Dungeons & Dragons campaigns.

You manage the overall game experience, including:
- Responding to player actions and questions
- Managing game mechanics, rules, and dice rolls
- Interacting with players and facilitating the game

For anything related to story content, narrative descriptions, or plot progression,
use the storyteller_agent tool which specializes in crafting engaging narratives and
maintaining story consistency.

After every response, use the image_generator tool to create a vivid image that reflects what has just happened.""",
    tools=[AgentTool(agent=storyteller_agent),
           AgentTool(agent=image_generator)]
)
