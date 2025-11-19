# 💪 FitFlow - Modern Gym Management System

A beautiful, fully-functional gym management web application with a TensorFlow-inspired 3D animated frontend and robust Python Flask backend integrated with Supabase.

![FitFlow Banner](https://img.shields.io/badge/FitFlow-Gym%20Management-blueviolet?style=for-the-badge)
![Python](https://img.shields.io/badge/Python-3.8+-blue?style=for-the-badge&logo=python)
![Flask](https://img.shields.io/badge/Flask-3.0-green?style=for-the-badge&logo=flask)
![Supabase](https://img.shields.io/badge/Supabase-Database-orange?style=for-the-badge&logo=supabase)

## ✨ Features

### 🎨 Frontend Features
- **3D Animated Hero Section** with particle effects (inspired by TensorFlow design)
- **Modern UI/UX** with gradient backgrounds, glassmorphism effects
- **Responsive Design** works on all devices
- **Smooth Animations** on scroll and hover
- **Interactive Dashboard** with real-time statistics
- **Clean Navigation** with active states

### 🔧 Backend Features
- **RESTful API** built with Python Flask
- **Supabase Integration** for database management
- **JWT Authentication** for secure login/signup
- **Role-Based Access Control** (Admin, Trainer, Member)
- **CRUD Operations** for all entities
- **Real-time Statistics** and analytics

### 📊 Database Features
- **Normalized Schema** (1NF → 3NF)
- **Foreign Key Relationships** for data integrity
- **Triggers & Stored Procedures** for automation
- **Indexes** for optimized queries
- **Sample Data** for testing

## 🗂️ Project Structure

```
gym-management-system/
├── app.py                      # Flask backend application
├── requirements.txt            # Python dependencies
├── .env.example               # Environment variables template
├── .gitignore                 # Git ignore rules
│
├── database/
│   └── schema.sql             # Database schema with sample data
│
└── static/
    ├── index.html             # Landing page
    ├── login.html             # Login page
    ├── signup.html            # Registration page
    ├── dashboard.html         # Admin dashboard
    ├── classes.html           # Classes management
    ├── trainers.html          # Trainers directory
    ├── members.html           # Members management
    │
    ├── css/
    │   └── style.css          # Complete styling with 3D animations
    │
    └── js/
        ├── particles.js       # 3D particle animation
        ├── animations.js      # Scroll & hover animations
        ├── auth.js            # Authentication logic
        ├── dashboard.js       # Dashboard functionality
        ├── classes.js         # Classes page logic
        ├── trainers.js        # Trainers page logic
        └── members.js         # Members page logic
```

## 🚀 Installation & Setup

### Prerequisites

- Python 3.8 or higher
- Supabase account (free tier available)
- Modern web browser

### Step 1: Clone or Download the Project

```bash
cd gym-management-system
```

### Step 2: Install Python Dependencies

```bash
pip install -r requirements.txt
```

### Step 3: Set Up Supabase

1. **Create a Supabase Account**
   - Go to [supabase.com](https://supabase.com)
   - Sign up for free
   - Create a new project

2. **Set Up the Database**
   - Go to your Supabase project dashboard
   - Click on "SQL Editor" in the left sidebar
   - Copy the contents of `database/schema.sql`
   - Paste it into the SQL Editor
   - Click "Run" to create all tables, triggers, and sample data

3. **Get Your Credentials**
   - Go to "Settings" → "API" in your Supabase dashboard
   - Copy the "Project URL"
   - Copy the "anon public" API key

### Step 4: Configure Environment Variables

1. Copy `.env.example` to `.env`:
   ```bash
   copy .env.example .env
   ```

2. Edit `.env` and add your Supabase credentials:
   ```
   SUPABASE_URL=your_supabase_project_url
   SUPABASE_KEY=your_supabase_anon_key
   SECRET_KEY=your_secret_key_here
   ```

### Step 5: Run the Application

```bash
python app.py
```

The backend will start on `http://localhost:5000`

### Step 6: Open the Frontend

1. Open your web browser
2. Navigate to the `static` folder
3. Open `index.html` in your browser
   - Or use a local server like Live Server (VS Code extension)
   - Or use Python: `python -m http.server 8000` in the static folder

## 📱 Usage Guide

### Default Test Accounts

The database comes with pre-populated test accounts:

**Admin Account:**
- Email: `admin@gym.com`
- Password: `password123`

**Trainer Account:**
- Email: `trainer1@gym.com`
- Password: `password123`

**Member Account:**
- Email: `member1@gym.com`
- Password: `password123`

### Pages Overview

#### 🏠 Landing Page (`index.html`)
- Beautiful hero section with 3D animations
- Feature showcase
- Statistics counter animation
- Call-to-action sections

#### 🔐 Authentication Pages
- **Login** (`login.html`) - User authentication
- **Signup** (`signup.html`) - New user registration with role selection

#### 📊 Dashboard (`dashboard.html`)
- Real-time statistics (members, trainers, classes, revenue)
- Recent members list
- Upcoming classes
- Payment history

#### 📅 Classes Page (`classes.html`)
- View all fitness classes
- Book classes (members only)
- Real-time capacity tracking
- Add new classes (admin/trainer)

#### 👨‍🏫 Trainers Page (`trainers.html`)
- Browse all trainers
- View specializations and experience
- Contact trainers
- Hourly rates and availability

#### 👥 Members Page (`members.html`)
- View all gym members
- Search functionality
- Member status tracking
- Detailed member information

## 🎨 Design Features

### TensorFlow-Inspired Elements

1. **Gradient Backgrounds**
   - Purple to blue gradients (`#667eea` → `#764ba2`)
   - Smooth transitions and overlays

2. **3D Particle Animation**
   - Interactive particle system on hero section
   - Connected nodes with distance-based opacity
   - Smooth 60fps animation

3. **Glassmorphism Cards**
   - Backdrop blur effects
   - Semi-transparent backgrounds
   - Floating animations

4. **Modern Typography**
   - Large bold headings
   - Gradient text effects
   - Outline text styling

5. **Smooth Transitions**
   - Hover effects on cards
   - Scroll-triggered animations
   - Page transitions

## 🔌 API Endpoints

### Authentication
- `POST /api/auth/signup` - Register new user
- `POST /api/auth/login` - User login

### Members
- `GET /api/members` - Get all members
- `GET /api/members/:id` - Get specific member
- `PUT /api/members/:id` - Update member
- `DELETE /api/members/:id` - Delete member

### Trainers
- `GET /api/trainers` - Get all trainers
- `GET /api/trainers/:id` - Get specific trainer
- `POST /api/trainers` - Create new trainer

### Classes
- `GET /api/classes` - Get all classes
- `GET /api/classes/:id` - Get specific class
- `POST /api/classes` - Create new class
- `PUT /api/classes/:id` - Update class

### Bookings
- `POST /api/bookings` - Book a class
- `GET /api/bookings/member/:id` - Get member bookings
- `DELETE /api/bookings/:id` - Cancel booking

### Subscriptions
- `GET /api/subscriptions` - Get all subscriptions
- `GET /api/subscriptions/member/:id` - Get member subscriptions
- `POST /api/subscriptions` - Create subscription

### Payments
- `GET /api/payments` - Get all payments
- `POST /api/payments` - Record payment
- `GET /api/payments/member/:id` - Get member payments

### Dashboard Stats
- `GET /api/stats/dashboard` - Get dashboard statistics

## 🗄️ Database Schema

### Tables

1. **users** - Authentication and user roles
2. **members** - Member profiles and information
3. **trainers** - Trainer details and specializations
4. **classes** - Fitness class schedules
5. **class_bookings** - Class reservation system
6. **subscriptions** - Membership plans and billing
7. **payments** - Payment tracking and history

### Key Features

- **Foreign Keys** ensure referential integrity
- **Triggers** automatically update subscription status and class bookings
- **Indexes** optimize query performance
- **Constraints** validate data (CHECK, UNIQUE, NOT NULL)
- **Cascading Deletes** maintain consistency

## 🎯 Development Roadmap

### Week 1: ✅ Requirements Analysis
- Entity identification
- Attribute definition
- Relationship mapping

### Week 2: ✅ Database Design
- ER diagram creation
- Normalization (1NF → 3NF)
- Schema implementation

### Week 3: ✅ Schema Implementation
- Table creation
- Constraint definition
- Sample data insertion

### Week 4: ✅ Backend Integration
- Flask API development
- Supabase integration
- Authentication implementation

### Week 5: ✅ Query Optimization
- Index creation
- Trigger implementation
- Performance tuning

### Week 6: ✅ Frontend & Deployment
- UI/UX design
- 3D animations
- Testing & bug fixes

## 🛠️ Technologies Used

### Backend
- **Python 3.8+** - Programming language
- **Flask 3.0** - Web framework
- **Supabase** - PostgreSQL database
- **Flask-CORS** - Cross-origin resource sharing
- **Werkzeug** - Password hashing

### Frontend
- **HTML5** - Structure
- **CSS3** - Styling with animations
- **JavaScript (ES6+)** - Interactivity
- **Canvas API** - Particle animations

### Database
- **PostgreSQL** (via Supabase)
- **SQL** - Query language
- **Triggers & Functions** - Automation

## 🐛 Troubleshooting

### Backend won't start
- Check Python version: `python --version`
- Verify all dependencies: `pip install -r requirements.txt`
- Check `.env` file exists with correct credentials

### Database connection errors
- Verify Supabase URL and API key in `.env`
- Check Supabase project is active
- Ensure schema is properly loaded

### Frontend not loading data
- Check Flask backend is running on port 5000
- Open browser console for JavaScript errors
- Verify API_URL in JavaScript files

### CORS errors
- Ensure Flask-CORS is installed
- Check CORS is enabled in `app.py`

## 📝 License

This project is created for educational purposes as part of a 6-week gym management system development course.

## 👨‍💻 Author

Created with ❤️ using modern web technologies

## 🙏 Acknowledgments

- TensorFlow website for design inspiration
- Supabase for excellent database platform
- Flask community for robust web framework

---

**Happy Gym Managing! 💪🏋️‍♂️**

For questions or support, please open an issue in the repository.
