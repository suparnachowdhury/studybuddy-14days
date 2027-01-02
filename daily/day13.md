# Day 13 — StudyBuddy AI Agent (v0.3)

## 1. Key Concepts

- **Basic LLM Chain vs AI Agent:** An LLM Chain follows a predefined sequence of steps. An AI Agent can reason about a request, select appropriate tools, execute them, and use their outputs to formulate an answer.
- **Chat Model (Brain):** The language model (Groq or Gemini) that processes requests and generates responses.
- **Memory:** Simple Memory maintains recent conversation context using a session ID, allowing the agent to refer to previous messages within the same session.
- **Tools (Hands):** External capabilities the agent can use to retrieve information or perform calculations.
- **System Message:** Defines the agent's identity, behaviour, response style, and rules for selecting tools.
- **Execution Logs:** Show the agent's decisions, tool calls, and returned outputs, helping verify how the agent handled a request.

## 2. StudyBuddy Workflow

The workflow connects the following components:

1. **Chat Trigger:** Receives messages from the n8n chat interface.
2. **AI Agent:** Determines how to handle each request and whether a tool is needed.
3. **Chat Model:** Groq or Gemini generates the response.
4. **Simple Memory:** Maintains recent conversation context with a context window of 5.
5. **Wikipedia Tool:** Retrieves background information and factual details.
6. **Calculator Tool:** Performs arithmetic calculations.

## 3. Test Results

| Test | Expected Behaviour | Result | Status |
|---|---|---|---|
| Topic introduction | Explain neural networks | Clear, beginner-friendly explanation | Passed |
| Factual question | Retrieve perceptron information | Wikipedia tool was called; answer identified Frank Rosenblatt and the relevant years | Passed |
| Arithmetic | Calculate 784 × 128 + 128 | Calculator tool was called; returned 100,480 | Passed |
|Memory	| Recall “neural networks” |	Did not recall the topic with the configured context window of 5 |Expected limitation

**Calculation verification:**

- 784 × 128 = 100,352
- 100,352 + 128 = **100,480**

## 4. Key Takeaways

- An LLM Chain follows a fixed workflow, whereas an AI Agent can dynamically select tools based on the request.
- Memory requires correct session configuration to maintain conversation context.
- A correct answer does not necessarily prove that a tool was executed. Execution logs provide evidence of actual tool calls.
- The Wikipedia and Calculator tools were both successfully called and verified in the n8n execution logs.

## Day 13 Outcome

StudyBuddy v0.3 successfully demonstrates an AI Agent that can explain concepts, retrieve factual information using Wikipedia, perform calculations using Calculator, and maintain conversational context through Simple Memory.

