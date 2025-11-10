"""
# AI Assistant Backend System

A production-ready AI assistant that connects to 5 external systems via REST APIs and provides natural language querying with role-based access control.

## 🎯 Features

- **Natural Language Querying**: Ask questions in plain English
- **Multi-System Integration**: Connects to 5 external APIs (PetPooja, Sangam, University, PulsePro, Info)
- **Role-Based Access Control**: Head Office vs Store Owner permissions
- **AI-Powered Summaries**: Uses OpenAI to generate human-readable summaries
- **Concurrent API Calls**: Fetches data from multiple sources simultaneously
- **JWT Authentication**: Secure token-based authentication
- **FastAPI**: Modern, fast Python web framework

## 📁 Project Structure

```
ai-assistant/
├── main.py                          # FastAPI application entry point
├── requirements.txt                 # Python dependencies
├── .env.example                     # Environment variables template
├── README.md                        # This file
│
├── app/
│   ├── auth/                        # Authentication module
│   │   ├── __init__.py
│   │   ├── routes.py               # Login/register endpoints
│   │   ├── jwt_handler.py          # JWT token creation/validation
│   │   ├── utils.py                # Auth dependencies
│   │   └── models.py               # Auth-related models
│   │
│   ├── adapters/                    # External API adapters
│   │   ├── petpooja_adapter.py     # Billing & sales
│   │   ├── sangam_adapter.py       # Ticket management
│   │   ├── university_adapter.py   # Training & recipes
│   │   ├── pulsepro_adapter.py     # Audits & inspections
│   │   └── info_adapter.py         # Company information
│   │
│   ├── orchestrator/                # AI orchestration layer
│   │   ├── __init__.py
│   │   ├── routes.py               # Main query endpoint
│   │   ├── intent_parser.py        # NLP query parsing
│   │   ├── summarizer.py           # AI summary generation
│   │   └── utils.py                # Helper functions
│   │
│   ├── db/                          # Database configuration
│   │   ├── config.py               # SQLAlchemy setup
│   │   └── models.py               # User & Store models
│   │
│   ├── schemas/                     # Pydantic schemas
│   │   ├── user_schema.py          # User-related schemas
│   │   └── query_schema.py         # Query request/response
│   │
│   └── core/                        # Core configuration
│       ├── config.py               # Settings management
│       └── security.py             # Password hashing
```

## 🚀 Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment

```bash
cp .env.example .env
```

Edit `.env` and add your API keys:

```ini
DATABASE_URL=sqlite:///./ai_assistant.db
JWT_SECRET=your-super-secret-jwt-key
OPENAI_API_KEY=your_openai_api_key

# Add your 5 external API credentials
PETPOOJA_API_URL=https://api.petpooja.com/v1
PETPOOJA_API_KEY=your_key_here
# ... (repeat for all 5 services)
```

### 3. Initialize Database

```python
# Run this once to create tables
python -c "from app.db.config import init_db; init_db()"
```

### 4. Start Server

```bash
uvicorn main:app --reload
```

The API will be available at: `http://localhost:8000`

API Documentation: `http://localhost:8000/docs`

## 📝 Usage Examples

### 1. Register a User

```bash
curl -X POST "http://localhost:8000/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "manager@example.com",
    "name": "Store Manager",
    "password": "securepass123",
    "role": "StoreOwner",
    "store_ids": [12]
  }'
```

### 2. Login

```bash
curl -X POST "http://localhost:8000/auth/login" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "manager@example.com",
    "password": "securepass123"
  }'
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### 3. Query the AI Assistant

```bash
curl -X POST "http://localhost:8000/assist/query" \
  -H "Authorization: Bearer YOUR_JWT_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "query": "Show me March 2025 sales and open tickets for store 12"
  }'
```

Response:
```json
{
  "summary": "Store 12 generated ₹2.3M in sales during March 2025, showing a 15% increase from the previous month. There are currently 14 open tickets, with 12 resolved this month. The store's audit score is 92/100, indicating strong compliance.",
  "data": {
    "PetPooja (Sales)": {
      "total_sales": 2300000,
      "transactions": 1456,
      "average_bill": 1580
    },
    "Sangam (Tickets)": {
      "open_tickets": 14,
      "resolved_tickets": 12,
      "total_tickets": 26
    }
  },
  "sources": ["PetPooja (Sales)", "Sangam (Tickets)"]
}
```

## 🔐 Role-Based Access Control

### Head Office Role
- Can access **all stores**
- Full visibility across the organization
- Example JWT payload:
```json
{
  "sub": "1",
  "role": "HeadOffice",
  "stores": []
}
```

### Store Owner Role
- Can only access **assigned stores**
- Limited to their own store data
- Example JWT payload:
```json
{
  "sub": "2",
  "role": "StoreOwner",
  "stores": [12, 14]
}
```

## 🧠 Natural Language Examples

The system understands various query formats:

- "Show me sales for March 2025 for store 12"
- "Get open tickets for store 14"
- "What's the audit score for store 12?"
- "Show training modules for store 12"
- "Get store 12 information and tickets"

## 🔧 API Adapters

Each adapter handles a specific external system:

| Adapter | Purpose | Key Methods |
|---------|---------|-------------|
| **PetPoojaAdapter** | Billing & Sales | `get_sales()`, `get_billing_summary()` |
| **SangamAdapter** | Ticket Management | `get_tickets()`, `get_ticket_stats()` |
| **UniversityAdapter** | Training & Recipes | `get_training_modules()`, `get_recipes()` |
| **PulseProAdapter** | Audits & Inspections | `get_audits()`, `get_inspection_score()` |
| **InfoAdapter** | Company Info | `get_store_info()`, `get_company_policies()` |

## 🛡️ Security Features

1. **JWT Authentication**: Secure token-based auth with expiration
2. **Password Hashing**: Bcrypt for secure password storage
3. **Role-Based Access**: Enforced at API level
4. **API Key Management**: Secure storage in environment variables
5. **HTTPS Ready**: Production-ready security headers

## 📊 Database Schema

### Users Table
- `id`: Primary key
- `email`: Unique user email
- `name`: User full name
- `password_hash`: Bcrypt hashed password
- `role`: "HeadOffice" or "StoreOwner"

### Stores Table
- `id`: Primary key
- `name`: Store name
- `region`: Geographic region

### UserStoreMapping Table
- `user_id`: Foreign key to Users
- `store_id`: Foreign key to Stores

## 🚀 Deployment

### Local Development
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

### Production (with Gunicorn)
```bash
gunicorn main:app -w 4 -k uvicorn.workers.UvicornWorker --bind 0.0.0.0:8000
```

### Docker (Optional)
```dockerfile
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]
```

## 🧪 Testing

```bash
# Test health endpoint
curl http://localhost:8000/health

# View API documentation
open http://localhost:8000/docs
```

## 🔄 Adding New API Adapters

To add a new external system:

1. Create `app/adapters/newsystem_adapter.py`
2. Follow the existing adapter pattern
3. Add configuration to `.env`
4. Update `app/orchestrator/routes.py` to include new adapter
5. Add intent keywords to `intent_parser.py`

## 📚 Dependencies

- **FastAPI**: Modern web framework
- **Uvicorn**: ASGI server
- **httpx**: Async HTTP client
- **SQLAlchemy**: Database ORM
- **PyJWT**: JWT token handling
- **OpenAI**: AI summarization
- **Passlib**: Password hashing
- **Pydantic**: Data validation

## 🐛 Troubleshooting

### Database Errors
```bash
# Reset database
rm ai_assistant.db
python -c "from app.db.config import init_db; init_db()"
```

### API Connection Issues
- Verify API keys in `.env`
- Check API endpoint URLs
- Ensure external APIs are accessible

### JWT Token Expired
- Tokens expire after 24 hours (configurable)
- Login again to get a new token

## 📖 API Documentation

Once running, visit:
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

## 🎯 Next Steps

1. **Add More Intents**: Extend `intent_parser.py` with more keywords
2. **Caching**: Add Redis for API response caching
3. **Rate Limiting**: Implement rate limiting per user
4. **Logging**: Add structured logging with ELK stack
5. **Monitoring**: Integrate with Prometheus/Grafana
6. **Testing**: Add unit and integration tests

## 📄 License

Proprietary - Internal Use Only

## 👥 Support

For issues or questions, contact the development team.

---

**Built with ❤️ using FastAPI and OpenAI**
"""

