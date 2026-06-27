
CHUNKS = [
    {
        "id": "project_aiandrag_overview",
        "text": "Rohan built a complete local RAG learning system called AiAndRAG using Python, LangChain, ChromaDB, Neo4j, and Ollama. The project covers the full RAG pipeline from document chunking and embeddings through retrieval, reranking, query transformation, and LangGraph agentic AI workflows.",
        "metadata": {
            "section": "projects",
            "type": "learning_project",
            "project": "AiAndRAG",
            "source": "aiandrag",
            "skills": ["Python", "LangChain", "ChromaDB", "Neo4j", "Ollama", "LangGraph", "RAG"]
        }
    },
    {
        "id": "project_aiandrag_phase1_basic_rag",
        "text": "In Phase 1 of AiAndRAG, Rohan implemented the basic RAG pipeline. This included loading documents, splitting them into chunks, generating embeddings, storing vectors in ChromaDB, retrieving relevant context, and generating answers using a local LLM through Ollama.",
        "metadata": {
            "section": "projects",
            "type": "learning_project",
            "project": "AiAndRAG",
            "phase": "Phase 1",
            "topic": "basic_rag_pipeline",
            "source": "aiandrag",
            "skills": ["Document Loading", "Chunking", "Embeddings", "ChromaDB", "Ollama", "LangChain"]
        }
    },
    {
        "id": "project_aiandrag_phase1_document_chunking",
        "text": "Rohan practiced document chunking in AiAndRAG by breaking raw documents into smaller semantic chunks suitable for retrieval. The goal was to improve answer quality by ensuring each chunk contained focused and meaningful context for vector search.",
        "metadata": {
            "section": "projects",
            "type": "learning_project",
            "project": "AiAndRAG",
            "phase": "Phase 1",
            "topic": "document_chunking",
            "source": "aiandrag",
            "skills": ["Text Splitting", "Semantic Chunking", "RAG Preprocessing"]
        }
    },
    {
        "id": "project_aiandrag_phase1_vector_store",
        "text": "Rohan used ChromaDB as the local vector database in AiAndRAG. The system stored embedded document chunks and retrieved the most relevant chunks based on user questions, enabling local semantic search for RAG workflows.",
        "metadata": {
            "section": "projects",
            "type": "learning_project",
            "project": "AiAndRAG",
            "phase": "Phase 1",
            "topic": "vector_database",
            "source": "aiandrag",
            "skills": ["ChromaDB", "Vector Search", "Embeddings", "Semantic Retrieval"]
        }
    },
    {
        "id": "project_aiandrag_phase2_advanced_rag",
        "text": "In Phase 2 of AiAndRAG, Rohan explored advanced RAG techniques such as improved retrieval, query rewriting, multi-query retrieval, contextual compression, and better prompt design. These techniques were used to increase answer relevance and reduce weak retrieval results.",
        "metadata": {
            "section": "projects",
            "type": "learning_project",
            "project": "AiAndRAG",
            "phase": "Phase 2",
            "topic": "advanced_rag",
            "source": "aiandrag",
            "skills": ["Advanced RAG", "Query Rewriting", "Multi-query Retrieval", "Prompt Engineering", "Contextual Compression"]
        }
    },
    {
        "id": "project_aiandrag_phase2_retrieval_optimization",
        "text": "Rohan improved retrieval quality in AiAndRAG by experimenting with retrieval strategies that return more accurate context to the LLM. This included tuning how queries are transformed, how chunks are selected, and how irrelevant context is reduced before answer generation.",
        "metadata": {
            "section": "projects",
            "type": "learning_project",
            "project": "AiAndRAG",
            "phase": "Phase 2",
            "topic": "retrieval_optimization",
            "source": "aiandrag",
            "skills": ["Retrieval Optimization", "Query Transformation", "Context Filtering", "RAG Evaluation"]
        }
    },
    {
        "id": "project_aiandrag_phase2_prompt_engineering",
        "text": "Rohan used prompt engineering in AiAndRAG to control how the LLM answers questions from retrieved context. The prompts were designed to encourage grounded answers, avoid hallucination, and make the model rely only on available knowledge base content.",
        "metadata": {
            "section": "projects",
            "type": "learning_project",
            "project": "AiAndRAG",
            "phase": "Phase 2",
            "topic": "prompt_engineering",
            "source": "aiandrag",
            "skills": ["Prompt Engineering", "Grounded Generation", "LLM Response Control"]
        }
    },
    {
        "id": "project_aiandrag_phase3_agentic_rag",
        "text": "In Phase 3 of AiAndRAG, Rohan worked on agentic RAG workflows using LangGraph and LangChain. The system introduced multi-step reasoning, tool usage, query decomposition, and routing logic to handle more complex questions across different sources.",
        "metadata": {
            "section": "projects",
            "type": "learning_project",
            "project": "AiAndRAG",
            "phase": "Phase 3",
            "topic": "agentic_rag",
            "source": "aiandrag",
            "skills": ["LangGraph", "LangChain", "Agentic AI", "Tool Calling", "Query Decomposition", "Routing"]
        }
    },
    {
        "id": "project_aiandrag_phase3_multi_tool_agent",
        "text": "Rohan built a multi-tool agent in AiAndRAG that could decide which tool or retrieval path to use based on the user query. This helped simulate real-world AI assistants that combine vector search, structured logic, and LLM-based reasoning.",
        "metadata": {
            "section": "projects",
            "type": "learning_project",
            "project": "AiAndRAG",
            "phase": "Phase 3",
            "topic": "multi_tool_agent",
            "source": "aiandrag",
            "skills": ["Multi-tool Agent", "LangGraph", "Tool Routing", "LLM Reasoning"]
        }
    },
    {
        "id": "project_aiandrag_phase3_query_decomposition",
        "text": "Rohan implemented query decomposition in AiAndRAG to break complex user questions into smaller sub-questions. Each sub-question could be processed separately and then combined into a final answer, improving performance on multi-part RAG queries.",
        "metadata": {
            "section": "projects",
            "type": "learning_project",
            "project": "AiAndRAG",
            "phase": "Phase 3",
            "topic": "query_decomposition",
            "source": "aiandrag",
            "skills": ["Query Decomposition", "Multi-step Reasoning", "RAG", "LangChain"]
        }
    },
    {
        "id": "project_aiandrag_graph_rag_neo4j",
        "text": "Rohan used Neo4j in AiAndRAG to learn graph-based retrieval concepts. The project explored how graph relationships can support RAG systems by connecting entities, concepts, and documents for more structured knowledge retrieval.",
        "metadata": {
            "section": "projects",
            "type": "learning_project",
            "project": "AiAndRAG",
            "topic": "graph_rag",
            "source": "aiandrag",
            "skills": ["Neo4j", "Graph RAG", "Knowledge Graph", "Entity Relationships"]
        }
    },
    {
        "id": "project_aiandrag_local_llm_ollama",
        "text": "AiAndRAG used Ollama to run local LLMs for experimentation without relying fully on cloud APIs. This allowed Rohan to test RAG pipelines, prompts, retrieval quality, and agentic workflows locally during the learning process.",
        "metadata": {
            "section": "projects",
            "type": "learning_project",
            "project": "AiAndRAG",
            "topic": "local_llm",
            "source": "aiandrag",
            "skills": ["Ollama", "Local LLM", "RAG Testing", "LLM Experimentation"]
        }
    }
]