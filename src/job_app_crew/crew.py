from crewai import Agent, Crew, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent
from crewai_tools import FileReadTool, ScrapeWebsiteTool, MDXSearchTool, SerperDevTool
from typing import List
from dotenv import load_dotenv

import os

load_dotenv()

@CrewBase
class JobAppCrew():
    agents: List[BaseAgent]
    tasks: List[Task]

    search_tool = SerperDevTool()
    scrape_tool = ScrapeWebsiteTool()
    serper_api_key = os.getenv("SERPER_API_KEY")
    if serper_api_key is not None:
        os.environ["SERPER_API_KEY"] = serper_api_key

    read_resume = FileReadTool(file_path='./fake_resume.md')
    semantic_search_resume = MDXSearchTool(mdx='./fake_resume.md')

    @agent
    def researcher(self) -> Agent:
        return Agent(
            config=self.agents_config['researcher'], # type: ignore[index]
            verbose=True,
            tools=[
                self.search_tool,
                self.scrape_tool
            ]
        )
    
    @agent
    def profiler(self) -> Agent:
        return Agent(
            config=self.agents_config['profiler'], # type: ignore[index]
            verbose=True,
            tools=[
                self.read_resume,
                self.semantic_search_resume,
                self.search_tool,
                self.scrape_tool
            ]
        )
    
    @agent
    def resume_strategist(self) -> Agent:
        return Agent(
            config=self.agents_config['resume_strategist'], # type: ignore[index]
            verbose=True,
            tools=[
                self.read_resume,
                self.semantic_search_resume,
                self.search_tool,
                self.scrape_tool
            ]
        )
    
    @agent
    def interview_preparer(self) -> Agent:
        return Agent(
            config=self.agents_config['interview_preparer'], # type: ignore[index]
            verbose=True,
            tools=[
                self.read_resume,
                self.semantic_search_resume,
                self.search_tool,
                self.scrape_tool
            ]
        )

    @task
    def research_task(self) -> Task:
        return Task(
            config=self.tasks_config['research_task'], # type: ignore[index]
            async_execution=True
        )
    
    @task
    def profile_task(self) -> Task:
        return Task(
            config=self.tasks_config['profile_task'], # type: ignore[index]
            async_execution=True
        )

    @task
    def resume_strategy_task(self) -> Task:
        return Task(
            config=self.tasks_config['resume_strategy_task'], # type: ignore[index]
            context=[self.research_task(), self.profile_task()],
            output_file='tailored_resume.md'
        )

    @task
    def interview_preparation_task(self) -> Task:
        return Task(
            config=self.tasks_config['interview_preparation_task'], # type: ignore[index]
            context=[self.research_task(), self.profile_task(), self.resume_strategy_task()],
            output_file='interview_materials.md'
        )

    @crew
    def crew(self) -> Crew:
        """Creates the JobAppCrew crew"""
        return Crew(
            agents=self.agents, 
            tasks=self.tasks, 
            verbose=True,
        )
