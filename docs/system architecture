
# System Architecture

## 1. Introduction

The Malay Tomyam Restaurant Menu Recommendation Chatbot is a web-based chatbot designed to help customers obtain restaurant menu information and receive food recommendations.

The system combines a web frontend, FastAPI backend, custom restaurant datasets, information retrieval and a Large Language Model (LLM).

## 2. System Components

### 2.1 Frontend

The frontend is developed using HTML, CSS and JavaScript. It provides the interface where customers can enter questions and view chatbot responses.

### 2.2 Backend

The backend uses Python and FastAPI to handle incoming requests, process user messages and coordinate the chatbot's response generation.

### 2.3 Menu Retrieval

The menu retrieval component uses the restaurant menu dataset to identify relevant food items based on customer requirements, such as budget, food category, ingredients, spiciness and dietary preferences.

### 2.4 FAQ Retrieval

The FAQ retrieval component uses Sentence Transformers and ChromaDB to retrieve relevant information from the restaurant question-and-answer dataset.

### 2.5 Large Language Model

The system integrates the Groq API to generate natural-language responses using the available information and instructions.

## 3. System Workflow

1. The customer enters a question through the chatbot interface.
2. The frontend sends the message to the FastAPI backend.
3. The backend processes the incoming request.
4. The system retrieves relevant menu or FAQ information.
5. The retrieved information is used in generating the chatbot response through the Groq API.
6. The backend returns the response to the frontend.
7. The customer views the chatbot's answer.

## 4. Architecture Diagram

![System Architecture](system_architecture.png)

**Figure 1: System Architecture of the Malay Tomyam Restaurant Menu Recommendation Chatbot.**

## 5. Technologies Used

| Component | Technology |
|---|---|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python, FastAPI |
| LLM Integration | Groq API |
| Text Embeddings | Sentence Transformers |
| Vector Database | ChromaDB |
| Dataset | CSV |

## 6. Conclusion

The system architecture demonstrates how the frontend, backend, custom datasets, retrieval components and LLM work together to provide restaurant menu information and recommendations.

