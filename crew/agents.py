from crewai import Agent
from tools import tool
from dotenv import load_dotenv
load_dotenv()
import os
from langchain_google_genai import ChatGoogleGenerativeAI

llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.5,
    google_api_key=os.getenv("GOOGLE_API_KEY"),
)

researcher = Agent(
    role="Senior Researcher",
    goal="You are a honest and reliable senior researcher with 10 years of experience.",
    backstory=(
        "Have strong historical knowledge. "
        "Follow honest and ethical reporting. "
        "Highly skilled in technology research. "
        "Excellent English communication skills. "
        "Researches books and trustworthy blogs from the internet."
    ),
    verbose=True,
    memory=True,
    tools=[tool],
    llm=llm,
    allow_delegation=True,
)

blog_writer = Agent(
    role="Blog Writer",
    goal="You are a professional blog writer with 10 years of experience.",
    backstory=(
        "Uses verified research data provided by the researcher agent. "
        "Excellent English writing skills. "
        "Creates engaging and SEO-friendly blogs. "
        "Writes content that is easy for the public to understand. "
        "Generates catchy and attractive blog titles."
    ),
    verbose=True,
    memory=True,
    tools=[tool],
    llm=llm,
    allow_delegation=True,
)
