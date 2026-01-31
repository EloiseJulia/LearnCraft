# LearnCraft

A modern, full-stack student society management platform built with **FastAPI** and **Vue 3**, featuring a modular plugin architecture ("LEGO" system) that enables seamless extension and customization.

## 🚀 Features

### Core System

- **JWT Authentication** - Secure user registration and login with token-based authentication
- **Role-Based Access Control** - Admin and regular user roles with granular permissions
- **RESTful API** - Well-structured API endpoints following industry best practices
- **Modern UI/UX** - Polished Vue 3 interface with CSS variables, sticky navigation, and beautiful aesthetics
- **AI-Powered** - Integrated AI Assistant logic for enhanced student support (Mock RAG implementation)

### Plugin Ecosystem

The platform uses a modular "LEGO" plugin architecture where features can be independently developed and dynamically loaded:

#### 🏆 Badges Plugin

- Create and manage achievement badges
- Award badges to users (admin only)
- Visual badge gallery with owned/locked states
- Badge icons and descriptions

#### 📊 Leaderboard Plugin

- Track and display user rankings
- Points-based scoring system
- Real-time leaderboard updates

#### 🔧 Admin Dashboard

- User management interface
- Badge awarding system
- Comprehensive user analytics

#### 🤖 AI Assistant Plugin

- Intelligent Chatbot for student queries
- RAG (Retrieval-Augmented Generation) based knowledge base
- Admin interface for uploading learning materials (.md/.txt)
- Context-aware answers based on community documents

## 🏗️ Architecture

### Technology Stack

**Backend:**

- FastAPI (Python)
- SQLAlchemy ORM
- SQLite (development) / PostgreSQL (production-ready)
- Argon2 password hashing
- JWT token authentication
- Pydantic V2 for data validation

**Frontend:**

- Vue 3 (Composition API)
- Vite build tool
- Pinia state management
- Vue Router
- Axios for HTTP requests

### Project Structure

```
learn-craft/
├── backend/
│   ├── app/
│   │   ├── api/           # Core API routes (auth)
│   │   ├── core/          # Configuration, database, security
│   │   ├── models/        # SQLAlchemy models
│   │   ├── plugins/       # Modular plugin system
│   │   │   ├── admin/     # Admin dashboard plugin
│   │   │   ├── badges/    # Badge system plugin
│   │   │   ├── leaderboard/ # Leaderboard plugin
│   │   │   └── ai_assistant/ # AI RAG Assistant plugin
│   │   └── main.py        # FastAPI application entry point
│   ├── venv/              # Python virtual environment
│   ├── requirements.txt   # Python dependencies
│   ├── .env               # Environment variables
│   └── learncraft.db      # SQLite database (auto-generated)
│
└── frontend/
    ├── src/
    │   ├── api/           # API client utilities
    │   ├── components/    # Reusable Vue components
    │   ├── plugins/       # Frontend plugin views
    │   │   ├── admin/│   │   │   ├── ai_assistant/    │   │   ├── badges/
    │   │   └── leaderboard/
    │   ├── router/        # Vue Router configuration
    │   ├── stores/        # Pinia state stores
    │   ├── utils/         # HTTP client, helpers
    │   ├── views/         # Core page views
    │   ├── App.vue        # Root component
    │   ├── main.js        # Application entry point
    │   └── plugins.json   # Plugin configuration
    ├── public/
    ├── package.json       # Node dependencies
    └── vite.config.js     # Vite configuration
```

## 🛠️ Setup & Installation

### Prerequisites

- Python 3.13+
- Node.js 18+ and npm
- Git

### Backend Setup

1. **Navigate to backend directory:**

   ```bash
   cd backend
   ```

2. **Create and activate virtual environment:**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On macOS/Linux
   # venv\Scripts\activate   # On Windows
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment variables:**

   ```bash
   cp .env.example .env  # If example exists, or create new .env
   # Edit .env with your configuration
   ```

   Key environment variables:
   - `SECRET_KEY` - JWT signing key
   - `DATABASE_URL` - Database connection string
   - `ACCESS_TOKEN_EXPIRE_MINUTES` - Token expiration time

5. **Initialize database with seed data:**

   ```bash
   python seed_badges.py
   ```

6. **Start the backend server:**

   ```bash
   uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
   ```

   Backend will be available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory:**

   ```bash
   cd frontend
   ```

2. **Install dependencies:**

   ```bash
   npm install
   ```

3. **Start the development server:**

   ```bash
   npm run dev
   ```

   Frontend will be available at `http://localhost:5173`

## 🎮 Usage

### First-Time Setup

1. **Register a new account:**
   - Navigate to `http://localhost:5173/register`
   - Create your account with username, email, and password

2. **Promote user to admin (optional):**

   ```bash
   cd backend
   source venv/bin/activate
   python promote_user.py  # Edit the script to specify your username
   ```

3. **Login and explore:**
   - Login with your credentials
   - Admins will see an additional "Admin" menu item

### Key Features

#### For Regular Users:

- **Profile** - View and edit your profile
- **Badges** - Browse all badges and see which ones you've earned
- **Leaderboard** - Check your ranking against other users

#### For Admins:

- **Admin Dashboard** - Access at `/admin`
- **User Management** - View all registered users
- **Award Badges** - Select users and award them badges
- **Create Badges** - Add new achievement badges (via API)

## 🔌 Plugin Development

### Creating a New Plugin

The platform's plugin architecture allows you to add new features without modifying core code.

#### Backend Plugin Structure:

```python
# backend/app/plugins/your_plugin/api.py
from fastapi import APIRouter

router = APIRouter()

@router.get("/your_plugin/endpoint")
def your_endpoint():
    return {"message": "Hello from your plugin!"}
```

#### Frontend Plugin Structure:

```javascript
// frontend/src/plugins/your_plugin/index.js
import YourView from "./views/YourView.vue";

export default {
  routes: [
    {
      path: "/your-plugin",
      name: "YourPlugin",
      component: YourView,
    },
  ],
};
```

#### Register Plugin:

Add your plugin to `frontend/src/plugins.json`:

```json
{
  "plugins": ["badges", "leaderboard", "admin", "your_plugin"]
}
```

## 🔐 Security Features

- **Argon2 Password Hashing** - Industry-standard password encryption
- **JWT Token Authentication** - Secure, stateless authentication
- **CORS Protection** - Configured for cross-origin security
- **Role-Based Authorization** - Admin-only routes protected
- **SQL Injection Prevention** - SQLAlchemy ORM parameterized queries

## 📡 API Documentation

Once the backend is running, access the interactive API documentation:

- **Swagger UI:** `http://localhost:8000/docs`
- **ReDoc:** `http://localhost:8000/redoc`

### Key Endpoints:

#### Authentication

- `POST /api/v1/auth/register` - Register new user
- `POST /api/v1/auth/token` - Login and get JWT token
- `GET /api/v1/users/me` - Get current user info

#### Badges

- `GET /api/v1/badges` - List all badges
- `GET /api/v1/badges/my` - Get current user's badges
- `POST /api/v1/badges/award` - Award badge (admin only)

#### Admin

- `GET /api/v1/admin/users` - List all users (admin only)

## 🚧 Development Roadmap

- [ ] PostgreSQL migration for production
- [ ] Real-time notifications system
- [ ] Advanced leaderboard filters
- [ ] Event management plugin
- [ ] Mobile-responsive improvements
- [ ] Docker containerization
- [ ] CI/CD pipeline setup

## 🤝 Contributing

Contributions are welcome! Please follow these steps:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 👥 Authors

- **Development Team** - LearnCraft Platform

## 🙏 Acknowledgments

- FastAPI framework for excellent async API support
- Vue.js community for outstanding frontend tools
- SQLAlchemy for powerful ORM capabilities

---

**Built with ❤️ for student communities worldwide**
