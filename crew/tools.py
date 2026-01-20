from crewai_tools import SerperDevTool
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize the tool for internet searching capabilities
tool = SerperDevTool()
