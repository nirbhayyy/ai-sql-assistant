# AI SQL Assistant 🚀

### Ask Questions in Plain English. Get SQL Queries.

An AI-powered application that helps users interact with relational databases using natural language. By combining **Django REST Framework, PostgreSQL, Retrieval-Augmented Generation (RAG), semantic search, and Large Language Models (LLMs)**, the project aims to simplify SQL query generation and database interaction.

Instead of manually writing complex SQL queries, users can ask questions in plain English and let the application assist with generating relevant SQL.

---

## 📌 Table of Contents

- [Overview](#-overview)
- [Key Features](#-key-features)
- [How It Works](#-how-it-works)
- [Technology Stack](#-technology-stack)
- [System Architecture](#-system-architecture)
- [Project Structure](#-project-structure)
- [Getting Started](#-getting-started)
- [Environment Configuration](#-environment-configuration)
- [Running the Application](#-running-the-application)
- [Security Considerations](#-security-considerations)
- [Future Improvements](#-future-improvements)
- [Project Status](#-project-status)

---

## 🎯 Overview

Writing SQL queries requires knowledge of database schemas, table relationships, joins, filtering, and aggregation.

The AI SQL Assistant aims to make database querying more accessible by translating natural-language questions into SQL queries using an LLM and relevant database schema context.

The project incorporates a Retrieval-Augmented Generation (RAG) pipeline to help provide the language model with relevant schema information when generating SQL.

### Example

**Natural-language question:**

> Show all customers from Pune.

**Generated SQL:**

```sql
SELECT *
FROM customers
WHERE city = 'Pune';
```

*The generated query is illustrative. Actual output depends on the connected database schema and the model's response.*

---

## ✨ Key Features

- **Natural-Language-to-SQL:** Convert plain-English questions into SQL queries.
- **RAG-Based Schema Retrieval:** Retrieve relevant database context to support SQL generation.
- **Database Connectivity:** Manage database connections through the application's connection workflow.
- **Schema Awareness:** Use schema information and table relationships to provide context for query generation.
- **SQL Execution Layer:** Execute generated queries through a dedicated execution component, subject to the application's validation and safety controls.
- **Credential Management:** Support secure handling of database connection credentials.
- **Interactive Web Interface:** Provide a frontend for interacting with the application.
- **Dashboard Capabilities:** Support database-query insights and visualizations where implemented.

*Feature availability depends on the current implementation and configuration.*

---

## ⚙️ How It Works

The application follows a natural-language-to-SQL workflow.

1. **User Input:** The user enters a question in plain English.
2. **Database Context:** The application identifies the relevant database connection and schema.
3. **Schema Retrieval:** The RAG pipeline retrieves relevant schema information using semantic search.
4. **Prompt Construction:** The user's question and retrieved context are provided to the LLM.
5. **SQL Generation:** The LLM generates a candidate SQL query.
6. **Query Validation:** The application should validate the generated SQL and enforce execution policies.
7. **Query Execution:** The execution component runs permitted queries against the selected database.
8. **Result Presentation:** The application returns query results to the user.

### Workflow

```text
User Question
     |
     v
Django REST API
     |
     v
Database Schema Context
     |
     v
RAG Retrieval Pipeline
     |
     v
Relevant Schema Information
     |
     v
LLM-Based SQL Generation
     |
     v
SQL Validation and Safety Checks
     |
     v
Database Query Execution
     |
     v
Results Returned to User
```

---

## 🛠️ Technology Stack

| Category              | Technologies                         |
| --------------------- | ------------------------------------ |
| Programming Language  | Python                               |
| Backend Framework     | Django                               |
| API Development       | Django REST Framework                |
| Relational Database   | PostgreSQL                           |
| Database Connectivity | SQLAlchemy                           |
| AI Integration        | Large Language Models (LLMs)         |
| Retrieval Pipeline    | Retrieval-Augmented Generation (RAG) |
| Text Embeddings       | Sentence Transformers                |
| Vector Search         | FAISS                                |
| Frontend              | HTML, CSS, JavaScript                |
| Configuration         | Environment variables and `.env`     |

*The table describes the project's intended stack. Refer to the source code and dependency file for the exact packages currently in use.*

---

## 🏗️ System Architecture

The application separates the API layer, retrieval pipeline, SQL generation, and database execution responsibilities.

| Component                 | Responsibility                                           |
| ------------------------- | -------------------------------------------------------- |
| Django Backend            | Handles application requests and backend workflows       |
| REST API                  | Exposes application functionality to the frontend        |
| Database Connection Layer | Establishes connections to configured databases          |
| Schema Processing         | Extracts or processes database schema information        |
| Embedding Component       | Converts schema-related text into vector representations |
| Retriever                 | Finds relevant schema context for a user's question      |
| SQL Generator             | Uses the question and retrieved context to generate SQL  |
| Query Executor            | Handles SQL execution against the selected database      |
| Frontend                  | Provides the user interface for database interaction     |

The exact implementation and responsibilities of individual components may evolve as the project develops.

---

## 📂 Project Structure

The following is a simplified representation. Update filenames and directories if your actual repository differs.

```text
AI-SQL-Assistant/
│
├── config/
│   └── Django project settings and configuration
│
├── sql_api/
│   ├── API endpoints and application logic
│   └── static/
│       └── CSS and frontend assets
│
├── RAG/
│   ├── README.md
│   ├── embedder.py
│   ├── retriever.py
│   ├── generator.py
│   ├── executor.py
│   └── faiss_index/
│
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

**Note:** This is a documentation example, not a verified inventory of every file. Check the actual repository before relying on this structure.

---

## 🚀 Getting Started

Follow these steps to set up the project locally.

### Prerequisites

Install or configure the following:

- Python compatible with the project's dependencies
- PostgreSQL
- Git
- An LLM provider API key, if required by your configuration

### 1. Clone the Repository

Replace `<repository-url>` with the actual URL of your GitHub repository.

```bash
git clone <repository-url>
cd <repository-folder>
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

Activate it on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

If `requirements.txt` is present:

```bash
python -m pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a local `.env` file in the project root.

You can use `.env.example` as a reference, if it contains all the variables required by your current configuration.

Example:

```dotenv
DJANGO_SECRET_KEY=replace-with-a-generated-secret
DJANGO_DEBUG=True
DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1

DB_NAME=your_database_name
DB_USER=your_database_user
DB_PASSWORD=your_database_password
DB_HOST=localhost
DB_PORT=5432
```

Add the relevant LLM API key and any other environment variables required by the project.

**Never commit your real `.env` file, API keys, Django secret key, or database credentials.**

### 5. Configure the Database

Create or select a PostgreSQL database and configure the connection details in `.env`.

Ensure PostgreSQL is running and that the configured user has the necessary permissions.

### 6. Run Django System Checks

```bash
python manage.py check
```

### 7. Apply Database Migrations

If the project uses Django models and migrations, run:

```bash
python manage.py migrate
```

### 8. Start the Development Server

```bash
python manage.py runserver
```

The local development server is typically available at:

```text
http://127.0.0.1:8000/
```

Use the endpoints and routes configured in the project to access the application's functionality.

*Additional setup may be required to configure database connections, initialize the vector index, or start the RAG pipeline.*

---

## 🔐 Security Considerations

AI-generated SQL must be treated as untrusted input.

Recommended security practices include:

- Store API keys, database passwords, and Django secrets in environment variables.
- Keep `.env` excluded from version control.
- Use database accounts with the minimum required privileges.
- Validate generated SQL before execution.
- Apply an explicit allowlist of permitted query operations.
- Prevent unauthorized access to database connections and query results.
- Use parameterized queries for user-supplied values wherever applicable.
- Apply query timeouts and result-size limits.
- Avoid exposing credentials, internal database details, or sensitive records in error messages.
- Load serialized models and vector-store artifacts only from trusted sources.

**Important:** Prompt instructions alone are not a security boundary. SQL validation, database permissions, and execution controls must be enforced by the application.

---

## 🔮 Future Improvements

Potential areas for further development include:

- [ ] Support additional relational databases, such as MySQL and SQLite.
- [ ] Improve SQL generation accuracy using schema-aware retrieval.
- [ ] Strengthen SQL validation and execution safety.
- [ ] Add automated tests for retrieval, SQL generation, and query execution.
- [ ] Improve error handling and database connection diagnostics.
- [ ] Add query history and saved queries.
- [ ] Improve dashboard visualizations and query-result presentation.
- [ ] Make vector-index creation reproducible.
- [ ] Add evaluation metrics for generated SQL correctness.
- [ ] Improve documentation and deployment workflows.

These are potential improvements, not claims that the features are already implemented.

---

## 📌 Project Status

**Status: Under Active Development**

The AI SQL Assistant is an evolving project exploring the integration of natural-language processing, LLMs, retrieval-augmented generation, and relational databases.

The implementation, supported configurations, and setup requirements may change as development continues.

---

## 👨‍💻 Author

Developed as a project exploring AI-assisted database querying, RAG pipelines, and natural-language-to-SQL generation.

---

⭐ If you find this project interesting, consider starring the repository on GitHub.
