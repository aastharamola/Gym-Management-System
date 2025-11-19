# QUICK START GUIDE - FitFlow Gym Management System

## 🚀 5-Minute Setup

### 1. Install Python Dependencies (1 minute)

Open Command Prompt in the project folder and run:

```bash
pip install -r requirements.txt
```

### 2. Set Up Supabase Database (2 minutes)

1. Go to [supabase.com](https://supabase.com) and create a free account
2. Create a new project (choose a name and password)
3. Wait for project to initialize (1-2 minutes)
4. Go to SQL Editor (left sidebar)
5. Copy all contents from `database/schema.sql`
6. Paste into SQL Editor and click "Run"

### 3. Configure Environment (1 minute)

1. In Supabase, go to Settings → API
2. Copy your "Project URL" and "anon public" key
3. Open `.env.example` and save it as `.env`
4. Paste your credentials:

```
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-anon-key-here
SECRET_KEY=any-random-string-here
```

### 4. Start the Backend (30 seconds)

```bash
python app.py
```

You should see: `Running on http://127.0.0.1:5000`

### 5. Open the Frontend (30 seconds)

1. Open the `static` folder
2. Double-click `index.html`
3. Or use VS Code Live Server extension

## 🎉 You're Ready!

### Test Login Credentials

**Member Account:**
- Email: `member1@gym.com`
- Password: `password123`

**Admin Account:**
- Email: `admin@gym.com`
- Password: `password123`

## 📱 What to Try

1. **Landing Page** - See the beautiful 3D animations
2. **Login** - Use test credentials above
3. **Dashboard** - View real-time statistics
4. **Classes** - Book a fitness class
5. **Trainers** - Browse expert trainers
6. **Members** - View all gym members

## 🆘 Having Issues?

### Backend Error?
- Make sure `.env` file exists with correct Supabase credentials
- Check Python version: `python --version` (needs 3.8+)

### Database Error?
- Verify you ran the entire `schema.sql` file in Supabase
- Check your Supabase project is active

### Frontend not showing data?
- Ensure Flask backend is running (Step 4)
- Check browser console for errors (F12)

### CORS Error?
- Restart the Flask server
- Make sure Flask-CORS is installed

## 🎨 Project Highlights

- ✅ **Beautiful 3D Animations** (TensorFlow-inspired)
- ✅ **Full Authentication** (Login/Signup)
- ✅ **Working Backend** (Python Flask + Supabase)
- ✅ **Real Database** (PostgreSQL with sample data)
- ✅ **Responsive Design** (Works on all devices)
- ✅ **Role-Based Access** (Admin, Trainer, Member)
- ✅ **Complete CRUD** (Create, Read, Update, Delete)

## 📚 Next Steps

1. Explore all pages (Home, Dashboard, Classes, Trainers, Members)
2. Try creating a new account
3. Book a class as a member
4. Add a new class as admin
5. View payment history
6. Check subscription plans

## 🛠️ Customization

Want to customize? Edit these files:

- **Colors**: `static/css/style.css` (search for `:root` variables)
- **Logo**: Change emoji in navigation
- **Sample Data**: Edit `database/schema.sql`
- **API**: Add routes in `app.py`

---

**Enjoy your gym management system! 💪**

Need help? Check the full `README.md` for detailed documentation.
