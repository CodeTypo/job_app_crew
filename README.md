# JobAppCrew Crew

Welcome to the JobAppCrew Crew project, powered by [crewAI](https://crewai.com). 

**Purpose:**
This project demonstrates how to build a multi-agent AI system for job application automation using the crewAI framework. It features AI agents that research job opportunities, analyze company profiles, strategically tailor resumes, and prepare comprehensive interview materials. The goal is to showcase collaborative AI agents working together to automate and optimize the job application process.

> **Note:** This project was developed as part of the "Multi AI Agent Systems with crewAI" course.
> The course itself used an older approach, but I took the effort to update and refactor this project so that it works seamlessly with the latest version of the crewAI framework and matches its newest conventions.

## Installation

Ensure you have Python >=3.10 <3.14 installed on your system. This project uses [UV](https://docs.astral.sh/uv/) for dependency management and package handling, offering a seamless setup and execution experience.

First, if you haven't already, install uv:

```bash
pip install uv
```

Next, navigate to your project directory and install the dependencies:

(Optional) Lock the dependencies and install them by using the CLI command:
```bash
crewai install
```
### Customizing

**Add your `OPENAI_API_KEY` into the `.env` file**
**Add your `SERPER_API_KEY` into the `.env` file**

You can tweak the project output by editing the `job_application_inputs` object in `src/job_app_crew/main.py` to change the input parameters for your agents and tasks.

## Running the Project

To kickstart your crew of AI agents and begin task execution, run this from the root folder of your project:

```bash
$ crewai run
```

This command initializes the job_app_crew Crew, assembling the agents and assigning them tasks as defined in your configuration.

This example, unmodified, will run the crew to create `interview_materials.md` and `tailored_resume.md` files with the output of research on the specified job posting and company analysis in the root folder.

## Understanding Your Crew

The job_app_crew Crew is composed of multiple AI agents, each with unique roles, goals, and tools. These agents collaborate on a series of tasks, defined in `config/tasks.yaml`, leveraging their collective skills to achieve complex job application objectives. The `config/agents.yaml` file outlines the capabilities and configurations of each agent in your crew.

### Agents:
- **Researcher**: Analyzes job postings and company information
- **Profiler**: Creates detailed company and role profiles
- **Resume Strategist**: Tailors resumes to match job requirements
- **Interview Preparer**: Generates comprehensive interview preparation materials
