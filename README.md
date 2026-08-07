````markdown
# 🌍 GlobeGuide AI

> **Plan smarter. Travel better. Powered by AI.**

## 📖 About the Project

Planning a trip usually means opening multiple websites to check the weather, popular attractions, local food, transportation, travel costs, and safety information. While planning a trip to **Kerala**, I realized how time-consuming and inconvenient this process could be.

That experience inspired me to build **GlobeGuide AI**—an AI-powered travel planning application that gathers everything you need for your journey in one place. Simply enter your destination, and GlobeGuide AI creates a personalized travel guide within seconds.

The application combines live travel data with multiple AI agents to generate destination insights, budget estimates, packing suggestions, safety information, and a day-wise itinerary. Users can also download their travel guide as a PDF for offline access.

---

## ✨ Features

- 🌍 Destination Overview
- 🌦️ Live Weather Updates
- 📍 Top Tourist Attractions
- 🍜 Local Food Recommendations
- 💰 Budget Planning
- 🧳 Smart Packing Checklist
- 🛡️ Safety Information
- 📅 Personalized AI Itinerary
- 📄 Downloadable Travel Guide PDF

---

## 🤖 How It Works

```text
                  User Enters Destination
                           │
                           ▼
             AI Travel Coordinator Agent
                           │
       ┌───────────┬────────────┬────────────┐
       ▼           ▼            ▼            ▼
   Weather      Attractions     Food      Budget
     Agent         Agent        Agent      Agent
       │           │            │           │
       └───────────┴────────────┴───────────┘
                           │
                           ▼
                 Safety & Packing Agent
                           │
                           ▼
                  Itinerary Generator
                           │
                           ▼
             Personalized Travel Guide
                           │
                           ▼
                  Download as PDF
```

---

## 🚀 What Makes GlobeGuide AI Different?

Instead of generating travel information using a single AI prompt, GlobeGuide AI follows a multi-agent workflow where specialized AI agents work together to create a complete travel guide.

During development, I also focused on improving performance and user experience by:

- ⚡ Reducing unnecessary API requests
- 🔍 Optimizing search queries using Tavily Search
- 🖼️ Loading destination images efficiently
- 🚀 Improving backend response times
- 🤖 Using specialized AI agents with LangGraph
- 🎨 Building a responsive React interface
- 🌐 Deploying a production-ready application

---

# 🛠️ Tech Stack

## Frontend

- React.js
- JavaScript
- HTML5
- CSS3
- Vite

## Backend

- Python
- FastAPI
- LangGraph
- LangChain

## AI & APIs

- Groq LLM
- Tavily Search API
- Weather API
- Google Places API
- Image API
- PDF Generation

## Deployment

- Vercel
- Render

---

# 📁 Project Structure

```text
GlobeGuide-AI/
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── assets/
│   ├── components/
│   ├── App.jsx
│   └── package.json
│
├── backend/
│   ├── agents/
│   ├── services/
│   ├── routes/
│   ├── models/
│   ├── utils/
│   ├── prompts/
│   ├── main.py
│   └── requirements.txt
│
├── README.md
├── .gitignore
└── .env.example
```

---

# 🚀 Getting Started

## 1. Clone the Repository

```bash
git clone https://github.com/yourusername/globeguide-ai.git

cd GlobeGuide-AI
```

---

## 2. Backend Setup

Create a virtual environment.

```bash
python -m venv venv
```

Activate the virtual environment.

### Windows

```bash
venv\Scripts\activate
```

### Linux / macOS

```bash
source venv/bin/activate
```

Install dependencies.

```bash
pip install -r requirements.txt
```

Run the backend server.

```bash
uvicorn main:app --reload
```

---

## 3. Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

---

# 🔑 Environment Variables

Create a `.env` file inside the backend folder.

```env
# Groq API
GROQ_API_KEY=your_groq_api_key

# Tavily Search API
TAVILY_API_KEY=your_tavily_api_key

# Weather API
WEATHER_API_KEY=your_weather_api_key

# Google Places API
PLACES_API_KEY=your_places_api_key

# Image API
IMAGE_API_KEY=your_image_api_key
```

---

# 📷 Screenshots

You can add screenshots here.

```text
screenshots/

home.png

travel-guide.png

itinerary.png

pdf-download.png
```

---

# 🌐 Live Demo

## 🚀 Application

https://lnkd.in/dEdjRbWw

## 📝 Development Blog

https://venkatasaiblogs.vercel.app/

## 📄 Sample Kerala Travel Guide

https://lnkd.in/dhi4Rv5Z

---

# 📚 What I Learned

Building GlobeGuide AI helped me gain practical experience in:

- Designing Agentic AI workflows
- LangGraph orchestration
- FastAPI backend development
- React frontend development
- REST API integration
- Prompt Engineering
- Multi-agent architecture
- Performance optimization
- PDF generation
- Deploying full-stack applications

More importantly, this project taught me how AI can simplify real-world tasks by combining information from multiple sources into a single, personalized experience.

---

# 🔮 Future Improvements

- ✈️ Flight recommendations
- 🏨 Hotel suggestions
- 🗺️ Interactive maps
- 🎙️ Voice-based travel assistant
- 💱 Currency converter
- 🌐 Multi-language support
- 📶 Offline travel guides
- 👨‍👩‍👧 Group travel planning
- 💸 Expense tracker
- ❤️ Favorite destinations
- 🔔 Travel reminders
- 📍 Nearby places recommendation

---

# 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.

```bash
git checkout -b feature-name
```

3. Commit your changes.

```bash
git commit -m "Add new feature"
```

4. Push your branch.

```bash
git push origin feature-name
```

5. Open a Pull Request.

---

# 📜 License

This project is licensed under the **MIT License**.

---

# 👨‍💻 Author

## Merugu Venkatasai

**B.Tech – Computer Science & Engineering (AI & Machine Learning)**

I'm passionate about building AI-powered applications that solve real-world problems. I enjoy working with **Python, FastAPI, LangGraph, React, and Generative AI**, and I'm always exploring new ways to create practical, user-focused solutions.

---

⭐ **If you found this project helpful, consider giving it a Star on GitHub!**
````
