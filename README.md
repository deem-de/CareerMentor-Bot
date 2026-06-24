# CareerMentor Bot

An AI-powered Telegram chatbot designed to help university students prepare for their careers through personalized guidance, CV analysis, interview preparation, and skills development recommendations.

## Project Overview

CareerMentor Bot addresses common challenges faced by students when entering the job market, including:

- Writing ATS-friendly resumes
- Preparing for job interviews
- Identifying skills gaps
- Exploring career paths
- Accessing career guidance anytime

The chatbot uses AI to provide personalized recommendations and career support through a Telegram interface.

## Features

### CV Review & ATS Analysis
- Resume evaluation
- ATS compatibility feedback
- Improvement suggestions
- Strengths and weaknesses analysis

### Interview Preparation
- Career-specific interview questions
- Sample answers
- Practical interview tips

### Skills Gap Analysis
- Identify missing skills
- Personalized learning recommendations
- Career readiness assessment

### Career Guidance
- Career path recommendations
- Professional development advice
- Industry insights

### Additional Features
- Arabic and English support
- Interactive Telegram interface
- AI-powered responses
- 24/7 availability

## Technology Stack

- Python 3.11
- Telegram Bot API
- python-telegram-bot
- Groq API
- Llama 3.3 70B
- Requests Library

## System Workflow

User → Telegram Bot → Prompt Builder → Groq API → Llama 3.3 70B → Response

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/CareerMentor-Bot.git
cd CareerMentor-Bot
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Configuration

Add your own credentials inside the Python file:

```python
TELEGRAM_TOKEN = "YOUR_TELEGRAM_TOKEN"
GROQ_API_KEY = "YOUR_GROQ_API_KEY"
```

## Run

```bash
python CareerMentor_Final.py
```

## Future Improvements

- PDF/DOCX CV upload support
- Voice mock interviews
- LinkedIn integration
- Cloud deployment
- User history tracking
- Advanced personalization

## Project Status

University AI Project Prototype

This repository was developed as part of an academic AI project to demonstrate the application of Large Language Models in career guidance and student support systems.

## Authors

CareerMentor Bot Team
