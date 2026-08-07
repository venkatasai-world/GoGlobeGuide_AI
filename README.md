# 🌍 GlobeGuide AI

> **Plan Smarter. Travel Better. Powered by AI.**

## 📖 About the Project

Planning a trip often requires visiting multiple websites to check weather, tourist attractions, local food, transportation, travel costs, and safety information. While planning a trip to Kerala, I realized how time-consuming this process could be.

To solve this problem, I built **GlobeGuide AI**, an AI-powered travel planning application that collects travel information from multiple sources and generates a personalized travel guide within seconds.

Users simply enter a destination, and GlobeGuide AI creates a complete travel plan, including weather updates, must-visit places, local food recommendations, budget estimates, packing suggestions, safety tips, and a day-wise itinerary. The guide can also be downloaded as a PDF for offline use.

---

## ✨ Features

- 🌍 Destination Overview
- 🌦️ Live Weather Updates
- 📍 Tourist Attractions
- 🍜 Local Food Recommendations
- 💰 Budget Planning
- 🧳 Smart Packing Checklist
- 🛡️ Safety Information
- 📅 Personalized AI Itinerary
- 📄 Downloadable Travel Guide (PDF)

---

## 🤖 AI Workflow

```text
User
 │
 ▼
Destination Input
 │
 ▼
Travel Coordinator Agent
 │
 ├── Weather Agent
 ├── Attractions Agent
 ├── Food Agent
 ├── Budget Agent
 ├── Safety Agent
 └── Packing Agent
 │
 ▼
Itinerary Generator
 │
 ▼
Travel Guide PDF
```

---

## 🚀 Performance Improvements

- Optimized API requests to reduce response time.
- Integrated Tavily Search for accurate travel information.
- Improved destination image loading.
- Implemented a multi-agent workflow using LangGraph.
- Designed a clean and responsive React interface.
- Deployed the frontend on Vercel and the backend on Render.

---

## 🛠️ Tech Stack

### Frontend

- React.js
- Vite
- HTML5
- CSS3
- JavaScript

### Backend

- Python
- FastAPI
- LangGraph
- LangChain

### AI & APIs

- Groq LLM
- Tavily Search API
- Weather API
- Google Places API
- Image API

### Deployment

- Vercel
- Render

---

## 📁 Project Structure

```text
GlobeGuide-AI/
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── components/
│   └── package.json
│
├── backend/
│   ├── agents/
│   ├── routes/
│   ├── services/
│   ├── utils/
│   ├── main.py
│   └── requirements.txt
│
├── README.md
├── .env.example
└── .gitignore
```

---

## 🚀 Installation

### Clone the Repository

```bash
git clone https://github.com/venkatasai-world/GoGlobeGuide_AI.git

cd GoGlobeGuide_AI
```

### Backend

```bash
cd backend

python -m venv venv

# Windows
venv\Scripts\activate

# Linux/macOS
source venv/bin/activate

pip install -r requirements.txt

uvicorn main:app --reload
```

### Frontend

```bash
cd frontend

npm install

npm run dev
```

---

## 🔑 Environment Variables

Create a `.env` file inside the backend folder.

```env
# Groq API
GROQ_API_KEY=your_groq_api_key

# Tavily Search API
TAVILY_API_KEY=your_tavily_api_key

# Weather API
WEATHER_API_KEY=your_weather_api_key

# Google Places API
PLACES_API_KEY=your_google_places_api_key

# Image API
IMAGE_API_KEY=your_image_api_key
```

---

## 🌐 Live Demo

### 🚀 Application

https://go-globe-guide-ai.vercel.app

### 🔗 Backend API

https://goglobeguide-ai-1.onrender.com/docs

### 📝 Development Blog

https://venkatasaiblogs.vercel.app/

---

## 📚 What I Learned

This project helped me strengthen my skills in:

- Agentic AI
- LangGraph
- FastAPI
- React
- API Integration
- Prompt Engineering
- Performance Optimization
- Full-Stack Development
- PDF Generation
- Cloud Deployment

More importantly, it showed me how AI can simplify travel planning by combining information from multiple sources into a single, personalized experience.

---

## 🔮 Future Improvements

- ✈️ Flight Recommendations
- 🏨 Hotel Suggestions
- 🗺️ Interactive Maps
- 🎙️ Voice-Based Assistant
- 💱 Currency Converter
- 🌐 Multi-Language Support
- 📶 Offline Travel Guides
- 👨‍👩‍👧 Group Trip Planning
- 💸 Expense Tracker

---

## 🤝 Contributing

Contributions are welcome.

1. Fork this repository.
2. Create a new feature branch.
3. Commit your changes.
4. Push the branch.
5. Open a Pull Request.

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Merugu Venkatasai**

**B.Tech – Computer Science & Engineering (AI & Machine Learning)**

Passionate about building AI-powered applications with **Python, FastAPI, React, LangGraph, and Generative AI** to solve real-world problems.

---

⭐ If you found this project useful, consider giving it a **Star** on GitHub!
