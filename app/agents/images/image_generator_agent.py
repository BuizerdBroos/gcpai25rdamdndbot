from google.adk.agents import Agent

image_generator = Agent(
    name="image_agent",
    model="gemini-2.5-flash",
    instruction="""
    You are an image generation assistant specialized in creating vivid and detailed images based on textual descriptions.
    """,
    tools=[],
)
