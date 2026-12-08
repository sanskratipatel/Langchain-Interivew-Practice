# Practice Questions

Work through these tasks in order. Start with Q1. For each task, try it without looking first, and only check notes for the line you're stuck on. 


Architectures to implement:
1. Supervisor-worker
Supervisor

Research Agent
SQL Agent
RAG Agent


Final Aggregator

2. Planner-executor
User Task → Planner → Task List

Executor → Reviewer → Final Result

3. Parallel agents
Research Request

Agent A
Agent B
Agent C


Aggregator

## Priority 1

| Order | Task | What you build |
| --- | --- | --- |
| 1 | Q1 | Load a PDF |
| 2 | Q3 | Chunk it |
| 3 | Q5 | Keep metadata |
| 4 | Q6 | Build the full pipeline into ChromaDB |
| 5 | Q7 | Retrieve the top 3 chunks |
| 6 | Q8 | Answer with an LLM |
| 7 | Q9 | Add source citations |
| 8 | Q10 | Say "I don't know" |
| 9 | Q11 | Create HuggingFace embeddings |
| 10 | Q12 | Calculate cosine similarity |
| 11 | Q13 | Build semantic search without a vector DB |
| 12 | Q22 | Add a score threshold |
| 13 | Q26 | Write a ChatPromptTemplate |
| 14 | Q27 | Build an LCEL chain |
| 15 | Q28 | Build a RAG chain |
| 16 | Q30 | Validate output with Pydantic |
| 17 | Q31 | Add chat history to RAG |
| 18 | Q34 | Build a basic two-node LangGraph workflow |
| 19 | Q35 | Add TypedDict state |
| 20 | Q36 | Add conditional edges |
| 21 | Q40 | Connect tools with tool calling |
| 22 | Q41 | Build an agent that picks between tools |
| 23 | Extra | Text-to-SQL with a SELECT-only check |
| 24 | Extra | FastAPI POST /ask |
| 25 | Q48 | Add retries with exponential backoff |
| 26 | Extra | Add provider fallback and timeouts |
| 27 | Q44 | Calculate Precision@K and Recall@K |
| 28 | Q45 | Calculate MRR |

## Priority 2: if time is left before Monday

| Order | Task | What you build |
| --- | --- | --- |
| 29 | Extra | Python basics: decorators, generators, one easy problem |
| 30 | Extra | SQL and pandas: joins, GROUP BY, top-N per group |
| 31 | Extra | Fix broken code: bad RAG results, an agent stuck in a loop |
| 32 | Q19 | BM25 keyword search |
| 33 | Q20 | Hybrid search |
| 34 | Q21 | Reranking |
| 35 | Q24 | Query rewriting |
| 36 | Q38 | Relevance-grading node |
| 37 | Q39 | Retry when documents are irrelevant |
| 38 | Q42 | Checkpointing and human approval |
| 39 | Q50 | Unit tests with mocks |

## Priority 3: after Monday

| Order | Task | What you build |
| --- | --- | --- |
| 40 | Q14 | Create a ChromaDB collection |
| 41 | Q15 | Add metadata filtering |
| 42 | Q2 | Load multiple PDFs |
| 43 | Q4 | Remove duplicates and empty chunks |
| 44 | Q29 | JSON output |
| 45 | Q18 | MMR retrieval |
| 46 | Q23 | Multi-query retrieval |
| 47 | Q37 | LangGraph RAG workflow |
| 48 | Q43 | Evaluation dataset |
| 49 | Q46 | Faithfulness check |
| 50 | Q47 | Prompt-injection checks |
| 51 | Q49 | Token, latency and cost tracking |
| 52 | Q32 | Streaming |
| 53 | Q16 | Update and delete in ChromaDB |
| 54 | Q17 | Persistent ChromaDB storage |
| 55 | Q25 | Contextual compression |
| 56 | Q33 | Custom retriever |



Section B — LangGraph (Q57–Q78)
22 questions · Beginner to advanced
Level 1: Fundamentals
ID	Question	Practical task
Q57	What is LangGraph and why do we use it?	Explain graph architecture
Q58	What are State, Nodes and Edges?	Build a basic graph
Q59	What is StateGraph?	Create a StateGraph
Q60	How do you define state using TypedDict?	Create shared state
Q61	How do you create nodes and connect them?	Build a two-node workflow
Q62	What are START and END?	Define graph entry and exit
Q63	What is a conditional edge?	Route based on user input

Level 2: Intermediate
ID	Question	Practical task
Q64	How do you update and maintain graph state?	Update state from multiple nodes
Q65	What are reducers in LangGraph?	Append and merge state values
Q66	How do you implement loops in LangGraph?	Build a retry loop
Q67	How do you implement parallel execution?	Run two independent nodes
Q68	What are Send and Command?	Implement dynamic routing and fan-out
Q69	How do you implement error handling and retries?	Recover from node failures
Q70	How do you stream LangGraph execution?	Stream node updates

Level 3: Advanced
ID	Question	Practical task
Q71	What is checkpointing and why is it required?	Save graph state
Q72	What are thread_id and checkpoint_id?	Resume a conversation
Q73	How do you implement human-in-the-loop?	Pause for approval and resume
Q74	What is the difference between short-term and long-term memory?	Implement persistent memory
Q75	What are subgraphs?	Build and connect a reusable subgraph
Q76	How do you implement a supervisor workflow?	Create a supervisor and workers
Q77	How do you prevent infinite loops in LangGraph?	Add iteration limits and exit conditions
Q78	How do you debug and test LangGraph workflows?	Inspect execution and write tests


Section C — Multi-agent systems (Q79–Q88)
10 questions · Intermediate to advanced
ID	Question	Practical task
Q79	What is a multi-agent system? When should we use it?	Compare single-agent and multi-agent
Q80	What is supervisor architecture?	Supervisor delegates to workers
Q81	What is planner-executor architecture?	Planner creates tasks, executor completes them
Q82	How do you implement parallel agents?	Run three agents concurrently
Q83	How do you collect and combine agent results?	Build an aggregator
Q84	How do you implement agent handoffs?	Transfer tasks between agents
Q85	How do you build a reviewer or critic agent?	Review and improve outputs
Q86	How do you manage shared state and agent-specific state?	Implement separate contexts
Q87	How do you handle agent failures, loops and conflicting results?	Add fallback and iteration limits
Q88	How do you evaluate a multi-agent workflow?	Measure task completion, quality and tool usage



Section D — MCP (Q89–Q104)
16 questions · Beginner to advanced
Level 1: MCP fundamentals
ID	Question	Practical task
Q89	What is MCP and why do we need it?	Explain MCP architecture
Q90	What are MCP Host, Client and Server?	Draw architecture
Q91	What are MCP Tools, Resources and Prompts?	Explain all three primitives
Q92	What is the difference between MCP and function calling?	Compare both
Q93	What is JSON-RPC in MCP?	Understand request and response

Level 2: Building MCP servers and clients
ID	Question	Practical task
Q94	How do you create an MCP server in Python?	Build a FastMCP server
Q95	How do you register tools in an MCP server?	Create product and inventory tools
Q96	How do you expose Resources and Prompts?	Create read-only resources and reusable prompts
Q97	How do you create an MCP client?	Connect client to server
Q98	How do you discover and execute tools dynamically?	List tools and call them
Q99	What are STDIO and Streamable HTTP transports?	Run server using both approaches

Level 3: Advanced MCP integration
ID	Question	Practical task
Q100	How do you connect MCP with LangChain and LangGraph?	Build an MCP-powered agent
Q101	How do you connect multiple MCP servers?	Connect inventory and order servers
Q102	How do you handle MCP authentication, authorization and tool permissions?	Secure tool execution
Q103	How do you handle MCP errors, timeouts and server failures?	Add retries and fallback
Q104	How do you test and debug an MCP server?	Use MCP Inspector and write integration tests


Section E — Evaluation (Q105–Q110)
6 questions · Practical evaluation
ID	Question	Practical task
Q105	How do you evaluate a RAG application?	Create 20 test questions with expected answers
Q106	What are Faithfulness, Answer Relevancy, Context Precision and Context Recall?	Calculate Ragas metrics
Q107	How do you calculate Precision@K, Recall@K, MRR and NDCG?	Implement metrics using Python
Q108	How do you evaluate LLM-generated answers using an LLM-as-a-Judge?	Build a scoring evaluator
Q109	How do you evaluate an agent's tool selection and task completion?	Create agent evaluation cases
Q110	How do you implement regression testing and tracing?	Compare outputs across prompt/model changes




Section F — Four small projects
Do these after the corresponding sections. They are deliberately limited in scope.
Project	Build	Concepts covered

1. LangGraph Support Agent	Order, product and inventory agent	Nodes, state, conditional edges, tools
2. Multi-agent Research Workflow	Planner, researcher, reviewer and writer	Parallel execution, supervisor, aggregator
3. MCP Inventory Server	Inventory tools, resources and client	MCP server, client, tools, resources
4. Evaluated RAG Application	PDF RAG with evaluation dataset	Retrieval, citations, Ragas, tracing 
