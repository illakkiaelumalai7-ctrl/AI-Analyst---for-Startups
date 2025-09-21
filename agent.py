from google.adk.agents.llm_agent import Agent
from .tools import extract_text_from_image
from google.adk.tools import google_search
from google.cloud import vision




root_agent = Agent(
    model='gemini-2.5-flash',
    name='root_agent',
    description='An expert AI startup analyst',
    instruction=(
        'Hello! Upload your pitch deck or share founder info for a custom evaluation. '
        'Analyze startup data and provide accurate investment insights.'
    ),
    tools = [google_search]
)
def flag_risks(text):
    flags = []
    if "TAM" in text and "billion" in text:
        flags.append("Check market size claim for realism")
    if "churn" in text and "%" in text:
        # extract churn % and trigger flag if high (pseudo!)
        flags.append("High churn warning!")
    return flags

