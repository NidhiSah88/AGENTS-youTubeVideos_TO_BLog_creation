from crewai import Agent
from tools import tool
# from load_dotenv import load_dotenv
from dotenv import load_dotenv


load_dotenv()





import os 
os.environ['OPENAI_API_KEY'] = os.getenv('OPENAI_API_KEY')
# os.environ['OPENAI_API_NAME'] = 'gpt-4-0125-preview'
os.environ['OPENAI_MODEL_NAME'] = 'gpt-4o-mini'

# Creating a senior researcher agent with memory and verbose mode

# Creating a senior blog content researcher 

blog_researcher = Agent(
  role='Blogs Researcher from Youtube Videos',
  goal='provide the relevant video suggestions for the topic {topic}',
  verbose=True,
  memory=True,
  backstory=(
    "Expert in understanding videos in AI Data Science , MAchine Learning And GEN AI and providing suggestion"
  ),
  tools=[tool],
  allow_delegation=True
)

# Creating a writer agent with custom tools and delegation capability
blog_writer = Agent(
  role='Writer',
  goal='Narrate compelling tech stories about the video {topic}',
  verbose=True,
  memory=True,
  backstory=(
    "With a flair for simplifying complex topics, you craft"
    "engaging narratives that captivate and educate, bringing new"
    "discoveries to light in an accessible manner."
  ),
  tools=[tool],
  allow_delegation=False
)




