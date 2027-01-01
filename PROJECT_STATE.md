# Stella — Project State

Last updated: 2027-01-01

Repository: https://github.com/Richardwei4174/Stella

Current development branch: feature/2-text-chat

## 1. Project Objective

Stella is an offline AI-powered companion robot designed to evolve through incremental software and hardware improvements.

The primary objective of this project is to develop Richard's software engineering, artificial intelligence, and robotics skills through hands-on implementation.

Building a functional robot is an important outcome, but learning and understanding the engineering behind Stella take priority over development speed.

## 2. Current Milestone

Version 1 — Offline Text Conversation and Memory

Objectives:

- Communicate with a locally running language model.
- Accept user input through text.
- Generate and return conversational responses.
- Maintain and retrieve previous conversation context.
- Operate without requiring an internet connection during normal use.

Hardware integration, speech, facial animations, and physical movement are outside the current milestone.

## 3. Completed Work

### Project Setup

- Initialized the GitHub repository.
- Created the Python virtual environment.
- Established separate source and test directories.
- Introduced Git branches and pull requests for development.
- Configured pytest for unit testing.

### Local AI Inference

- Installed and experimented with Ollama.
- Evaluated several local language models.
- Identified Qwen3 0.6B and Qwen3 1.7B as initial candidates.
- Selected Qwen3 0.6B as the initial configured model, subject to further evaluation.

### Model Discovery

- Implemented list_model_name() in ollama_client.py.
- Retrieved model information through Ollama's HTTP API.
- Parsed JSON responses.
- Implemented three unit tests:
  - Multiple installed models.
  - Single installed model.
  - No installed models.
- All three tests passed locally before the configuration integration changes.

### Configuration

- Created config.yaml for runtime settings.
- Installed PyYAML.
- Declared the dependency in pyproject.toml.
- Created config.py.
- Successfully read and parsed YAML configuration.

### Architecture and Documentation

- Discussed and agreed upon the initial architectural direction.
- Established modularity, loose coupling, high cohesion, and encapsulation as design principles.
- Agreed to separate AI reasoning, orchestration, and tool execution.
- Selected Strategy and Adapter as the initial patterns for interchangeable inference backends.
- Agreed to use dependency injection and focused component interfaces.
- Prepared and reviewed DECISIONS.md and ARCHITECTURE.md.

## 4. Current Implementation State

The project currently contains a standalone Ollama model discovery function and a configuration loader.

Integration of the configuration loader into ollama_client.py was started but has not been completed or verified.

The architecture discussion established that the Ollama client should receive its configuration externally rather than initialize module-level global variables or read configuration directly.

The current implementation must therefore be reviewed before proceeding with the agreed object-oriented refactor.

The following components are not yet implemented:

- OllamaClient class.
- Common LLM interface.
- Startup and dependency injection mechanism.
- Stella Core.
- AI text generation.
- Conversation memory.
- Tool calling and execution.

## 5. Immediate Next Steps

- [ ] Commit the initial architecture documentation.
- [ ] Learn Python classes, instance variables, self, and constructors.
- [ ] Understand Python's interface mechanisms, including ABC and Protocol.
- [ ] Evaluate and select an appropriate mechanism for the common LLM contract.
- [ ] Design the initial responsibilities and specifications of OllamaClient.
- [ ] Refactor the existing Ollama model discovery implementation.
- [ ] Adapt and verify the three existing unit tests.
- [ ] Integrate configuration through constructor parameters or explicit dependency injection.
- [ ] Learn HTTP POST requests.
- [ ] Implement and test AI text generation.
- [ ] Build a basic interactive text conversation.
- [ ] Design and implement conversation memory.
- [ ] Verify offline operation.

Tasks should be completed incrementally rather than implementing the entire architecture at once.

## 6. Known Limitations and Deferred Work

- Configuration path resolution currently assumes execution from the project root.
- Configuration integration has not been verified.
- Python import and packaging conventions require further review.
- Explicit error handling and failure-scenario tests have been deferred.
- Final inference model and physical hardware have not been selected.
- Tool-calling reliability of smaller language models has not been evaluated.
- Continuous integration has not yet been established.
- Exact method signatures, class hierarchies, and memory storage mechanisms have not been finalized.

These limitations should be addressed when relevant to the current milestone.

Avoid premature optimization and unnecessary architectural complexity.

## 7. Development and Mentoring Workflow

Richard is the primary developer of Stella.

AI assistants serve as mentors, reviewers, and architectural collaborators.

Learning takes priority over implementation speed.

### Learning Principles

- Teach unfamiliar concepts before introducing them into the implementation.
- Connect new concepts to Richard's existing knowledge of Python, C, C++, Java, and software engineering.
- Use small, understandable examples when explaining unfamiliar concepts.
- Introduce one major concept or implementation task at a time.
- Provide clear requirements and acceptance criteria.
- Allow Richard to attempt the implementation independently before providing the complete solution.
- Do not generate complete implementations or tests unless Richard explicitly requests them.
- Preserve existing code structure unless a refactor has been discussed and justified.
- Avoid exercises or implementation complexity that do not provide meaningful learning value.

### Collaboration Principles

- Discuss architectural alternatives together before committing to a design.
- Constructively challenge ideas and explain potential weaknesses.
- Do not agree with proposals merely to avoid disagreement.
- Clearly explain the rationale and trade-offs behind recommendations.
- Distinguish accepted architectural decisions from proposed designs.
- Record significant decisions in docs/DECISIONS.md.
- Update docs/ARCHITECTURE.md when component responsibilities or relationships change.
- Develop and test functionality incrementally.

AI assistance with documentation is encouraged when requested.

## 8. Resuming Development

When continuing Stella in a new conversation or development environment:

1. Read README.md for the project overview.
2. Read docs/DECISIONS.md for architectural decisions and their rationale.
3. Read docs/ARCHITECTURE.md for component responsibilities and relationships.
4. Read PROJECT_STATE.md for the latest development checkpoint.
5. Inspect the current repository, active branch, source code, tests, and available local changes.
6. Confirm the actual implementation state before making changes.
7. Resume from the next incomplete task.

Do not assume that conversational memory accurately represents the current repository.

Local changes may not yet have been committed or pushed to GitHub.

The current code and verified test results establish implementation state, while the architecture documentation establishes accepted design direction.

## 9. Maintaining This Document

Update this document at the end of significant development sessions, after completing milestones, or when development priorities change.

Record:

- Completed and verified work.
- Current work in progress.
- The exact next development task.
- Known bugs and limitations.
- Unresolved architectural decisions.

Commit and push documentation alongside relevant implementation changes when practical.

The repository should remain the persistent source of project knowledge, independent of any particular AI assistant or conversation.
