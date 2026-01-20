from crewai import Agent, Crew, Task, Process
from tools import tool
from tasks import researcher_task,blog_writer_task
from agents import researcher,blog_writer

crew=Crew(
    agents=[researcher,blog_writer],
    tasks=[researcher_task,blog_writer_task],
    process=Process.sequential,
    verbose=True
)

result=crew.kickoff(inputs={"topic":"India-US Tarrifs and Trade Relations"})

print(result)