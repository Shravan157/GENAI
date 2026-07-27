from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task
from crewai.agents.agent_builder.base_agent import BaseAgent

@CrewBase
class ResearchAndBlogCrew():
    agents: list[BaseAgent]  # auto-filled by @agent decorators
    tasks: list[BaseAgent]   # auto-filled by @task decorators

    agents_config = "config/agents.yaml"  # role/goal/backstory live here
    tasks_config = "config/tasks.yaml"    # description/expected_output live here

    ## ------------- Agents ----------------

    @agent
    def report_generator(self) -> Agent:
        return Agent(
            config = self.agents_config['report_generator']
        )

    @agent
    def blog_writer(self) -> Agent:
        return Agent(
            config = self.agents_config['blog_writer']
        )

    ## ----------- Tasks -------------------
    # definition order = execution order (sequential process)

    @task
    def reporting_task(self) -> Task:
        return Task(
            config = self.tasks_config['reporting_task']
        )

    @task
    def blog_writing_task(self) -> Task:
        return Task(
            config = self.tasks_config['blog_writing_task'],
            output_file = 'blogs/blog.md'  # only final task needs this, to save output
        )

    ### --------------- crew ---------------

    @crew
    def crew(self) -> Crew:
        return Crew(
            agents = self.agents,
            tasks = self.tasks,
            process = Process.sequential,
            verbose = True
        )