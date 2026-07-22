# GlobeGuide AI Backend

This is the FastAPI backend for GlobeGuide AI. It provides endpoints to generate AI-powered travel itineraries and reports.

## Features
- **FastAPI**: High performance, easy to learn, fast to code, ready for production.
- **AI Integration**: Uses Google Gemini to generate travel details.
- **PDF Generation**: Automatically generates downloadable PDF reports using ReportLab.
- **Dockerized**: Ready for deployment on any container platform.

## Getting Started

1. Create a virtual environment and install dependencies:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows use `venv\Scripts\activate`
   pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` and fill in your API keys:
   ```bash
   cp .env.example .env
   ```

3. Run the development server:
   ```bash
   uvicorn app.main:app --reload
   ```

## Deployment

The project is configured for seamless deployment to Render.
- Push the repository to GitHub.
- Connect the repository to Render.
- Render will automatically use the `render.yaml` blueprint to deploy the Web Service.
