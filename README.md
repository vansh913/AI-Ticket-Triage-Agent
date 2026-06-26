# 🎫 AI Ticket Triage Agent

An AI-powered web application that helps automate customer support ticket management using a locally hosted Large Language Model (LLM).

The application analyzes incoming support tickets, identifies their category, priority, sentiment, and responsible team, while also generating a suggested response. It stores every ticket in a SQLite database and provides an interactive analytics dashboard for better insights.

---

## 🚀 Features

### 🤖 AI Ticket Analysis

- Automatically classifies support tickets
- Predicts ticket priority (Low, Medium, High, Urgent)
- Detects customer sentiment
- Assigns the appropriate support team
- Generates a professional response using Phi-3

### 📋 Ticket Management

- Stores tickets in a SQLite database
- View complete ticket history
- Search tickets instantly
- Filter tickets by category
- Export ticket history as CSV
- Clear ticket history

### 📊 Analytics Dashboard

- Overview KPI cards
- Category distribution (Donut Chart)
- Priority distribution (Bar Chart)
- Ticket trend analysis
- Interactive ticket records table

---

## 🛠️ Tech Stack

| Technology | Usage               |
| ---------- | ------------------- |
| Python     | Backend Development |
| Streamlit  | User Interface      |
| Ollama     | Local LLM Runtime   |
| Phi-3      | AI Model            |
| SQLite     | Database            |
| Pandas     | Data Processing     |
| Plotly     | Data Visualization  |

---

## 📂 Project Structure

```text
AI-Ticket-Triage-Agent/
│
├── app_ollama.py
├── requirements.txt
├── README.md
├── .gitignore
├── tickets.db
└── screenshots/
    ├── dashboard.png
    ├── history.png
    └── analytics.png
```

---

## ⚙️ Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/yourusername/AI-Ticket-Triage-Agent.git

cd AI-Ticket-Triage-Agent
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Install Ollama

Download and install Ollama from:

https://ollama.com

### 4. Download the Phi-3 model

```bash
ollama pull phi3
```

### 5. Start Ollama

```bash
ollama serve
```

### 6. Launch the application

```bash
streamlit run app_ollama.py
```

---

## 💡 How It Works

1. Enter a customer support ticket.
2. The ticket is sent to the locally running Phi-3 model through Ollama.
3. The AI analyzes the ticket and predicts:
   - Category
   - Priority
   - Sentiment
   - Assigned Team
   - Suggested Response
4. The results are displayed instantly.
5. Ticket information is saved in SQLite.
6. Analytics dashboards are updated automatically.

---

## 📊 Dashboard Overview

### Dashboard

- AI-powered ticket analysis
- Priority indicators
- Suggested response
- Clean and responsive interface

### History

- Search tickets
- Filter by category
- Expandable ticket details
- CSV export
- Clear history

### Analytics

- Ticket records table
- KPI metrics
- Category distribution
- Priority distribution
- Ticket trend analysis

---

## 🔄 Workflow

```text
Customer Support Ticket
          │
          ▼
     Phi-3 (Ollama)
          │
          ▼
 AI Ticket Analysis
          │
          ▼
 SQLite Database
          │
          ▼
 Dashboard & Analytics
```

---

## 📸 Screenshots

### Dashboard

_(Add Dashboard Screenshot)_

### History

_(Add History Screenshot)_

### Analytics

_(Add Analytics Screenshot)_

---

## 🎯 Learning Outcomes

This project helped me gain practical experience with:

- Large Language Model (LLM) integration
- Prompt engineering
- Streamlit application development
- SQLite database management
- Interactive dashboard creation
- Data visualization using Plotly
- Session state management
- Building AI-powered business applications

---

## 🔮 Future Improvements

- User authentication
- Edit and delete tickets
- Multi-user support
- Email notifications
- Docker deployment
- REST API integration
- Cloud database support
- PDF report generation

---

## 👨‍💻 Author

**Vansh Munjal**

- GitHub: _Add your GitHub profile_
- LinkedIn: _Add your LinkedIn profile_

---

## ⭐ Support

If you found this project helpful or interesting, consider giving it a ⭐ on GitHub.
