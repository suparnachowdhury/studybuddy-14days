# Day 12 – Understanding n8n Fundamentals

Today, I learned the basic concepts of n8n and built a workflow that retrieves a Wikipedia article and uses an LLM to summarize it into three StudyBuddy learning points.

### 1. Triggers

A trigger starts a workflow when a particular event happens.

Examples:
- Manual Trigger: Starts when I click Execute Workflow.
- Schedule Trigger: Starts at a specified time.
- Webhook Trigger: Starts when an external application sends a request.
- Chat Trigger: Starts when a user sends a message.

In my project, I used a **Manual Trigger** to start the workflow.

### 2. Nodes

Nodes are the building blocks of an n8n workflow. Each node performs a specific task and passes its output to the next node.

My workflow uses:

- HTTP Request: Fetches a Wikipedia article.
- Edit Fields: Keeps only the `title` and `extract` fields.
- Basic LLM Chain: Sends the article text to an LLM and generates three learning points.
- Groq Chat Model: Provides the language model used by the chain.

### 3. JSON Items

JSON is a format for organizing and exchanging structured data.

In n8n, nodes generally pass data as arrays of items. Each item contains JSON data.

For example:

```json
[
  {
    "json": {
      "title": "Python",
      "extract": "Python is a high-level programming language."
    }
  }
]
```

My LLM output contained:

```json
[
  {
    "text": "- Python is a high-level, general-purpose language.\n- It uses indentation and automatic memory management.\n- It supports multiple programming styles."
  }
]
```

This shows how information moves through the workflow and how the final node returns its result.

### 4. Expressions

Expressions allow me to access and use data dynamically from previous nodes.

For example:

```javascript
{{ $json.title }}
```

Retrieves the `title` field from the current input item.

```javascript
{{ $json.extract }}
```

Retrieves the article text.

I used these expressions in Edit Fields and Basic LLM Chain to pass the Wikipedia information to the LLM without manually copying it.

### Key Takeaway

Triggers start workflows, nodes perform tasks, JSON items carry information, and expressions help access that information dynamically.

Understanding these four concepts is the foundation for building more advanced n8n automation and AI workflows.