from tools import tool
from crewai import Task
from agents import researcher,blog_writer


#creating a task for the researcher agent
researcher_task = Task(
    description="""
    Search the internet for the latest news on the topic {topic}.
    Refer books for the history of the topic.
    Refer blogs for the latest updates on the topic.
    Data should be well reeferenced and acknowledged
    """,
    expected_output="""
    Write a detailed report on the topic {topic}.
    Include the history of the topic.
    Include the latest updates on the topic.
    Include the impact of the topic on the world.
    """,
    tools=[tool],
    agent=researcher,
    output_file="researcher_output.txt"
)

#creating a task for the blog writer agent
blog_writer_task = Task(
    description="""
    Write a blog on the topic {topic}.
    Refer the data from the researcher_output.txt file.
    """,
    expected_output="""
    Write a blog on the topic {topic}.
    Write the content as a professional experienced blogger.
    It should be highly readable and informative.
    It should be engaging and interesting.
    It should be well-structured and well-organized.
    It should be well-written and well-edited.
    It should be well-formatted and well-designed.
    It should be well-proofread and well-checked.
    It should be well-researched and well-documented.
    It should be well-cited and well-referenced.
    It should be well-structured and well-organized.
    It should be well-written and well-edited.
    It should be well-formatted and well-designed.
    It should be well-proofread and well-checked.
    It should be well-researched and well-documented.
    It should be well-cited and well-referenced.
    """,
    agent=blog_writer,
    markdown=True,
    output_file="blog_writer_output.md"
)