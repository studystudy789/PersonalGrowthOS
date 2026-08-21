# Personal Growth OS - MVP

An AI-powered growth content generation pipeline that transforms raw information into personalized growth briefings based on user goals.

## Overview

This MVP demonstrates the core AI pipeline of the Personal Growth OS system:
- User provides a growth goal (e.g., "Become an excellent AI Engineer")
- User provides raw content (e.g., news article, blog post, technical documentation)
- AI analyzes the content through the lens of the user's growth goal
- System returns structured growth briefing with insights, learning points, and actionable items

## Features

- FastAPI-based REST API
- Integration with DeepSeek V3 AI model
- Docker containerization
- Environment-based configuration
- Structured JSON output with Pydantic validation
- Error handling and logging

## Tech Stack

- Python 3.12
- FastAPI
- Pydantic
- OpenAI-compatible DeepSeek API
- Docker & Docker Compose

## Quick Start

### Prerequisites

- Docker and Docker Compose
- DeepSeek API key (sign up at [deepseek.com](https://platform.deepseek.com/api_keys))

### Configuration

1. Copy the environment example file:
   ```bash
   cp .env.example .env
   ```

2. Edit `.env` and add your DeepSeek API key:
   ```
   DEEPSEEK_API_KEY=your_api_key_here
   DEEPSEEK_MODEL=deepseek-chat
   DEEPSEEK_API_BASE=https://api.deepseek.com
   ```

### Running the Application

Build and start the container:
```bash
docker compose up --build
```

The API will be available at `http://localhost:8000`

### API Documentation

Once running, access the interactive API documentation:
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## API Endpoints

### Health Check
```
GET /health
```
Returns:
```json
{"status": "ok"}
```

### Generate Growth Content
```
POST /api/v1/growth/generate
```
Request body:
```json
{
  "goal": "成为一名优秀的AI Engineer",
  "content": "这里是一段关于大型语言模型发展的新闻内容..."
}
```

Response (example):
```json
{
  "title": "大型语言模型最新进展对AI工程师的意义",
  "summary": "OpenAI发布了新模型...",
  "key_insights": [
    "新模型在推理能力上有显著提升",
    "多模态能力成为行业标准",
    "开源模型正在快速追赶"
  ],
  "why_it_matters": "作为AI工程师，了解最新模型进展有助于保持技术前沿，把握职业发展方向。",
  "learning_points": [
    "学习新模型的架构特点",
    "了解多模态技术实现原理"
  ],
  "action": "今天可以阅读一篇关于新模型技术细节的论文摘要",
  "question": "新模型的能力提升对你当前的项目有哪些潜在影响？"
}
```

## Testing

### Health Check Test
```bash
# Using curl
curl http://localhost:8000/health
```

### Generate Content Test
```bash
curl -X POST http://localhost:8000/api/v1/growth/generate \
  -H "Content-Type: application/json" \
  -d '{
    "goal": "成为一名优秀的AI Engineer",
    "content": "OpenAI released a new model with improved reasoning capabilities and multimodal understanding. The model demonstrates significant advancements in complex problem-solving and can process both text and images simultaneously."
  }'
```

### Running Tests
Run the included test with pytest:
```bash
docker compose exec app pytest tests/
```

## Project Structure

```
personal-growth-os/
├── app/
│   ├── main.py              # FastAPI application entry point
│   ├── config.py            # Configuration management
│   ├── api/
│   │   └── routes.py        # API route definitions
│   ├── schemas/
│   │   └── growth.py        # Pydantic models for request/response
│   ├── services/
│   │   └── deepseek.py      # DeepSeek AI service integration
│   └── prompts/
│       └── growth_prompt.py # AI prompt engineering
├── tests/
│   └── test_health.py       # Basic API tests
├── Dockerfile               # Docker build instructions
├── docker-compose.yml       # Docker Compose configuration
├── requirements.txt         # Python dependencies
├── .env.example             # Environment variables template
└── README.md               # This file
```

## Development

### Local Development Setup
1. Create and activate virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   uvicorn app.main:app --reload
   ```

### Environment Variables
- `DEEPSEEK_API_KEY`: Your DeepSeek API key (required)
- `DEEPSEEK_MODEL`: DeepSeek model name (default: deepseek-chat)
- `DEEPSEEK_API_BASE`: API base URL (default: https://api.deepseek.com)

## Error Handling

The system provides appropriate error responses for:
- Missing API key
- AI service unavailability
- Invalid request format
- Malformed AI responses

## Next Steps

This MVP focuses on the core AI pipeline. Future enhancements could include:
1. RSS/News ingestion system
2. User profiles and goal management
3. Growth path definitions
4. Scheduled content delivery
5. Learning progress tracking
6. Action task management
7. Integration with messaging platforms (LINE, Telegram)

## License

This project is proprietary. All rights reserved.