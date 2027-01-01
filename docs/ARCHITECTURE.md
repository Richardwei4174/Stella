# Stella — System Architecture

Last updated: 2027-01-01

## 1. Overview

Stella follows a modular, hybrid AI agent architecture that separates reasoning, orchestration, and execution.

The system is designed around clearly defined component responsibilities and contracts, allowing individual components to be replaced, updated, or extended with minimal impact on unrelated functionality.

Stella Core coordinates interactions between components, while the LLM interprets user input and proposes responses or actions. Specialized tools and controllers are responsible for executing those actions.

The architecture described in this document represents the intended direction of the project. Not all components have been implemented.

## 2. High-Level Architecture

```mermaid
flowchart TD
    Config[config.yaml] --> Loader[Configuration Loader]
    Loader --> Startup[Startup and Initialization]

    Startup -->|Inject dependencies| Core[Stella Core]

    User[User Input] --> Core

    Core <-->|Common contract| LLM[LLM Interface]
    LLM <--> Client[Selected LLM Client]
    Client <--> Engine[Inference Engine]

    Core <--> Registry[Tool Registry]
    Core <--> Executor[Tool Executor]

    Executor --> Memory[Memory]
    Executor --> Movement[Movement Controller]
    Executor --> Speech[Speech Controller]
    Executor --> Display[Display Controller]

    Core --> Output[User Response]
```

The diagram represents logical component relationships rather than a finalized class hierarchy.

## 3. Component Responsibilities

| Component | Responsibility |
|---|---|
| Configuration | Store runtime settings externally. |
| Configuration Loader | Read and parse runtime configuration. |
| Startup and Initialization | Select, initialize, and connect components using the configuration. |
| Stella Core | Coordinate user interactions, reasoning requests, and tool execution. |
| LLM Interface | Define the common contract for interchangeable inference implementations. |
| LLM Client | Translate standardized requests into backend-specific operations and return results. |
| Inference Engine | Execute AI inference and produce responses or proposed actions. |
| Tool Registry | Maintain available tools, descriptions, and accepted arguments. |
| Tool Executor | Validate and dispatch requested actions and return execution results. |
| Memory | Store and retrieve relevant information and conversation history. |
| Movement Controller | Perform movement operations and enforce independent safety constraints. |
| Speech Controller | Handle speech-related operations. |
| Display Controller | Manage visual output and facial expressions. |

Each component should encapsulate its implementation details and expose only the operations required by its consumers.

These responsibilities do not necessarily correspond to individual classes. Implementation boundaries will be refined as the project develops.

## 4. Dependency Management

Stella Core depends on component contracts rather than specific implementations wherever practical.

Startup code is responsible for:

1. Loading runtime configuration.
2. Selecting the required component implementations.
3. Initializing components with their required settings.
4. Supplying the initialized dependencies to Stella Core.

Components should not construct or retrieve their own dependencies unnecessarily.

This approach allows alternative implementations and test doubles to be supplied without modifying unrelated components.

## 5. Interchangeable LLM Backends

Stella initially uses Ollama for local inference.

```mermaid
classDiagram
    class StellaCore

    class LLMClient {
        <<interface>>
    }

    class OllamaClient
    class AlternativeClient
    class MockClient

    StellaCore --> LLMClient : depends on

    LLMClient <|.. OllamaClient
    LLMClient <|.. AlternativeClient
    LLMClient <|.. MockClient
```

All LLM implementations must satisfy the common contract.

Backend-specific communication and response formats are encapsulated within their corresponding implementations.

Provider-specific capabilities, such as Ollama model discovery, remain outside the common interface unless a shared requirement justifies their inclusion.

AlternativeClient and MockClient represent possible future implementations. The exact Python interface mechanism and method signatures have not yet been finalized.

## 6. Interaction Flow

A typical interaction follows these steps:

1. Stella Core receives user input.
2. Relevant conversation context is obtained when available.
3. Stella Core sends the input, context, and available tool descriptions to the LLM through the common interface.
4. The selected LLM client communicates with its inference engine.
5. The LLM returns a conversational response or proposes one or more actions.
6. Requested actions are validated before execution.
7. Valid actions are dispatched to the appropriate tools.
8. Tool execution results are returned to Stella Core.
9. Additional reasoning may be performed when necessary.
10. Stella presents the resulting response to the user.

The LLM proposes actions but does not directly execute hardware operations.

Safety-critical behavior must be enforced independently of the LLM.

Earlier versions of Stella will implement a simplified subset of this interaction flow.

## 7. Implementation Status

| Component | Status |
|---|---|
| YAML Configuration | Created locally |
| Configuration Loader | Working locally |
| Ollama Model Discovery | Implemented and unit tested |
| OllamaClient Class | Planned |
| Common LLM Interface | Planned |
| Startup and Dependency Injection | Planned |
| Stella Core | Planned |
| Text Generation | Planned |
| Conversation Memory | Planned |
| Tool Registry | Future |
| Tool Executor | Future |
| Speech Controller | Future |
| Display Controller | Future |
| Movement Controller | Future |

Detailed development progress and outstanding tasks are maintained in PROJECT_STATE.md.

## 8. Related Architecture Decisions

The reasoning and trade-offs behind this architecture are documented in [DECISIONS.md](DECISIONS.md).

- ADR-001: Modular Architecture
- ADR-002: Stella Core and AI Agent Architecture
- ADR-003: Interchangeable LLM Backends
- ADR-004: Configuration and Dependency Injection
- ADR-005: Interface Segregation

This document should be updated when significant architectural changes are introduced.
