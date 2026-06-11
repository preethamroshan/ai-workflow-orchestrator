# AI Workflow Orchestrator with LangGraph

## Overview

This project demonstrates how to build AI-powered workflows using LangGraph. It simulates a customer support assistant capable of routing user requests, extracting entities, selecting tools, handling clarification loops, escalating unresolved issues, and maintaining workflow state.

The goal of this project is to learn workflow orchestration patterns commonly used in AI agents and conversational systems.

---

## Demo

![Workflow Demo](assets/workflow-demo.png)

---

## Features

* Intent Classification using LLMs
* Entity Extraction
* Shared State Management
* Conditional Workflow Routing
* Structured Outputs with Pydantic
* Clarification Loops for Missing Information
* Escalation to Human Support
* Tool Selection within Workflows
* Dynamic Tool Execution using a Tool Registry
* Workflow Checkpointing with LangGraph
* Logging and Observability

---

## Architecture

```text
User Input
     │
     ▼
Entity Extractor
     │
     ▼
Intent Router
     │
     ├──────── FAQ Workflow
     │
     ├──────── Refund Workflow
     │
     └──────── Order Workflow
                   │
                   ▼
            Tool Selector
                   │
                   ▼
             Tool Registry
                   │
                   ▼
            Tool Execution
                   │
                   ▼
             Confirmation
```

---

## Example Workflows

### Order Status

User:

```text
Where is my order? My order id is 123
```

Flow:

```text
Entity Extraction
→ Intent Routing
→ Tool Selection
→ Shipping Status Tool
→ Response Generation
```

---

### Order Cancellation

User:

```text
Cancel my order. Order id is 123
```

Flow:

```text
Entity Extraction
→ Intent Routing
→ Tool Selection
→ Cancel Order Tool
→ Confirmation
```

---

### Clarification Loop

User:

```text
Where is my order?
```

Assistant:

```text
Please provide your order ID.
```

User:

```text
123
```

Flow resumes from the existing workflow and completes the order lookup.

---

## Technologies Used

* Python
* LangGraph
* LangChain
* Groq API
* Llama 3.1 8B Instant
* Pydantic
* SQLite Checkpointing

---

## Project Structure

```text
ai-workflow-orchestrator/

├── graphs/
│   └── support_workflow.py

├── nodes/
│   ├── router.py
│   ├── entity_extractor.py
│   ├── order_tool_selector.py
│   ├── order_node.py
│   ├── refund_node.py
│   ├── faq_node.py
│   ├── clarification_node.py
│   ├── escalation_node.py
│   ├── confirmation_node.py
│   └── fallback_node.py

├── schemas/
│   ├── intent_schema.py
│   └── tool_schema.py

├── tools/
│   └── order_tools.py

├── services/
│   ├── llm.py
│   └── logger.py

├── state/
│   └── workflow_state.py

├── experiments/
│   ├── checkpoint_demo.py
│   ├── test_structured_output.py
│   └── test_tool_selector.py

├── main.py
├── requirements.txt
└── README.md
```

---

## Key Concepts Learned

### Workflow Orchestration

Building multi-step AI workflows using LangGraph StateGraph.

### State Management

Sharing and updating state across workflow nodes.

### Structured Outputs

Using Pydantic schemas to validate LLM-generated JSON outputs.

### Tool Selection

Allowing an LLM to choose the correct capability within a workflow.

### Dynamic Tool Execution

Executing tools through a registry pattern rather than hardcoded logic.

### Clarification Loops

Collecting missing information before continuing a workflow.

### Checkpointing

Persisting workflow state and restoring execution using LangGraph checkpoints.

---

## Sample Queries

```text
Where is my order? My order id is 123

Show my order details. Order id is 456

Cancel my order. Order id is 123

I want my money back

What are your timings?
```

---

## Future Improvements

While this project successfully demonstrates AI workflow orchestration using LangGraph, there are several enhancements that could be implemented to make it production-ready:

### Memory & Persistence

* Store conversation history in a database for long-term memory.
* Support session recovery after application restarts.
* Implement user-specific conversation tracking.

### Observability & Monitoring

* Integrate LangSmith for workflow tracing and debugging.
* Track node execution times and workflow performance metrics.
* Build dashboards for monitoring workflow health and usage.

### Human Handoff

* Create a dedicated escalation queue for human agents.
* Preserve full conversation context during handoff.
* Add agent notes and resolution tracking.

### Tool Reliability

* Implement automatic retries for failed tool calls.
* Add timeout handling and fallback strategies.
* Improve error recovery for external service failures.

### Advanced Workflow Capabilities

* Support multi-step customer workflows.
* Add sentiment analysis for customer interactions.
* Introduce dynamic workflow selection based on conversation context.
* Enable workflow versioning and A/B testing.

### Scalability

* Support concurrent workflow execution.
* Add database-backed checkpointing.
* Deploy as a scalable API service with containerization.

### Multi-Channel Support

* Integrate WhatsApp, SMS, Email, and Web Chat channels.
* Maintain shared conversation context across channels.
* Support channel-specific workflow customization.


---