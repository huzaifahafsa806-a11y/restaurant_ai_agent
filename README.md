
# 🍽️ Haveeli – AI Restaurant Assistant

An intelligent AI-powered restaurant assistant built using **Python, Pydantic AI, Google Gemini, and Streamlit**.

Haveeli provides customers with an interactive conversational experience to explore the restaurant menu, place food orders, make table reservations, and register complaints through an AI-powered assistant.

## ✨ Key Features

### 1. Restaurant Information
- Provides restaurant details and opening hours.
- Answers restaurant-related questions.
- Displays menu categories, food items, and prices.
- Uses a restaurant knowledge base for accurate responses.

### 2. Food Order Management
- Helps customers select menu items.
- Calculates order subtotal and delivery charges.
- Calculates the final payable amount.
- Collects customer name, email, and delivery address.
- Requests customer confirmation before saving an order.
- Generates a unique order ID.
- Stores confirmed orders in a CSV file.

### 3. Table Reservation Management
- Collects customer name and email.
- Collects reservation date and time.
- Collects number of guests.
- Validates reservation details.
- Checks table availability.
- Prevents overlapping reservations.
- Assigns an available table.
- Generates a unique reservation ID.
- Saves reservations in a CSV file.

### 4. Complaint Management
- Accepts customer order IDs.
- Verifies order IDs against saved orders.
- Collects complaint descriptions.
- Generates a unique complaint ID.
- Saves complaints with Pending Review status.
- Provides complaint review information.

### 5. Interactive AI Assistant
- Conversational AI interface.
- Maintains chat history during the session.
- Handles restaurant-related customer queries.
- Provides food recommendations.
- Supports order, reservation, and complaint workflows.

## 🖥️ Application Screenshots

### Home Page
![Home Page](screenshots/01_home_page.png)

### Restaurant Menu
![Menu Page](screenshots/02_menu_page.png)

### Food Recommendations
![Food Recommendations](screenshots/03_food_recommendations.png)

### Table Reservation
![Reservation](screenshots/04_reservation.png)

### Reservation Validation
![Reservation Validation](screenshots/05_reservation_validation.png)

### Complaint Handling
![Complaint Handling](screenshots/06_complaint_handling.png)

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.11.9 | Programming language |
| Pydantic AI | AI agent framework |
| Google Gemini | Large Language Model |
| Streamlit | Web application interface |
| CSV | Data storage |
| JSON | Restaurant knowledge base |
| python-dotenv | Environment configuration |

## 📁 Project Structure

```text
restaurant_ai_agent/
│
├── knowledge_base/
│   └── restaurant.json
│
├── tools/
│   ├── order_tools.py
│   ├── reservation_tools.py
│   └── complaint_tools.py
│
├── data/
│   ├── orders.csv
│   ├── reservations.csv
│   └── complaints.csv
│
├── screenshots/
│   ├── 01_home_page.png
│   ├── 02_menu_page.png
│   ├── 03_food_recommendations.png
│   ├── 04_reservation.png
│   ├── 05_reservation_validation.png
│   └── 06_complaint_handling.png
│
├── app.py
├── agent.py
├── config.py
├── test_agent.py
├── test_gemini.py
├── test_knowledge.py
├── test_reservation.py
│
├── .env.example
├── .gitignore
├── requirements.txt
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/huzaifahafsa806-a11y/restaurant_ai_agent.git
```

### 2. Navigate to the Project Folder

```bash
cd restaurant_ai_agent
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file using `.env.example` as a template.

Add your Google Gemini API key and configure the model name using the variable names provided in `.env.example`.

**Important:** Never upload your actual `.env` file or API key to GitHub.

### 7. Run the Application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

## 🧪 Testing

Individual project components can be tested using the following commands:

**Test Gemini Connection**

```bash
python -u test_gemini.py
```

**Test AI Agent**

```bash
python -u test_agent.py
```

**Test Restaurant Knowledge Base**

```bash
python test_knowledge.py
```

**Test Reservation Functionality**

```bash
python test_reservation.py
```

## 💾 Data Storage

The application uses CSV files to store customer transactions and records.

- `orders.csv` – Confirmed food orders.
- `reservations.csv` – Customer table reservations.
- `complaints.csv` – Registered customer complaints.

These files are stored locally in the `data/` directory.

## 🔐 Security and Validation

- API keys are stored in environment variables.
- Customer information is validated before reservation creation.
- Placeholder names and email addresses are rejected.
- Orders require explicit customer confirmation before saving.
- Complaints require a valid existing order ID.

## 🎯 Project Objective

The objective of this project is to demonstrate how AI agents and external tools can automate common restaurant operations through natural language conversations.

The project combines conversational AI, tool calling, data validation, and CSV-based record management into one application.

## 👩‍💻 Developer

**Project:** Haveeli – AI Restaurant Assistant

**Framework:** Pydantic AI

**Programming Language:** Python

**AI Model:** Google Gemini

---

*Developed as an AI Agent project.*
