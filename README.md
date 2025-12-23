# Flask Portfolio Website

A modern, responsive portfolio website built with Flask, featuring beautiful animations, gradient designs, and a clean user interface.

## 🌟 Features

- **Responsive Design** - Works perfectly on all devices (desktop, tablet, mobile)
- **Modern UI/UX** - Beautiful gradients, animations, and transitions
- **About Me Section** - Showcase your background and information
- **Education & Skills** - Display your academic background and technical skills
- **Projects Showcase** - Highlight your best work with detailed descriptions
- **Contact Form** - Allow visitors to get in touch with you
- **Social Media Integration** - Links to GitHub, LinkedIn, and email
- **404 Error Page** - Custom error handling
- **Interactive Elements** - Smooth scrolling, hover effects, and animations

## 📋 Prerequisites

- Python 3.8 or higher
- pip (Python package installer)
- Git (optional, for version control)

## 🚀 Installation & Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Customize Your Portfolio

Edit the `app.py` file and update the `portfolio_data` dictionary with your information:

```python
portfolio_data = {
    'name': 'Your Name',
    'title': 'Your Title',
    'email': 'your.email@example.com',
    'phone': '+1 234 567 8900',
    'location': 'Your City, Country',
    'github': 'https://github.com/yourusername',
    'linkedin': 'https://linkedin.com/in/yourusername',
    'about': 'Your bio here...',
    # ... update skills, education, projects, achievements
}
```

### 3. Run Locally

```bash
python app.py
```

Visit `http://localhost:5000` in your browser to see your portfolio!

## 🌐 Deployment Options

### Option 1: Deploy to Render (Recommended - Free)

1. Create a free account at [Render.com](https://render.com)

2. Create a new file named `render.yaml` (already included):
```yaml
services:
  - type: web
    name: portfolio
    env: python
    buildCommand: pip install -r requirements.txt
    startCommand: gunicorn app:app
    plan: free
```

3. Push your code to GitHub

4. In Render dashboard:
   - Click "New +" → "Web Service"
   - Connect your GitHub repository
   - Render will automatically detect settings
   - Click "Create Web Service"

5. Your portfolio will be live at: `https://your-app-name.onrender.com`

### Option 2: Deploy to PythonAnywhere

1. Create a free account at [PythonAnywhere.com](https://www.pythonanywhere.com)

2. Open a Bash console and clone your repository:
```bash
git clone https://github.com/yourusername/portfolio.git
cd portfolio
```

3. Create a virtual environment:
```bash
mkvirtualenv --python=/usr/bin/python3.10 myportfolio
pip install -r requirements.txt
```

4. Set up web app:
   - Go to "Web" tab
   - Click "Add a new web app"
   - Choose "Manual configuration" → Python 3.10
   - Set source code directory: `/home/yourusername/portfolio`
   - Set working directory: `/home/yourusername/portfolio`

5. Edit WSGI configuration file:
```python
import sys
path = '/home/yourusername/portfolio'
if path not in sys.path:
    sys.path.append(path)

from app import app as application
```

6. Reload the web app. Visit: `https://yourusername.pythonanywhere.com`

### Option 3: Deploy to Heroku

1. Install Heroku CLI and login:
```bash
heroku login
```

2. Create a `Procfile` (already included):
```
web: gunicorn app:app
```

3. Create and deploy:
```bash
heroku create your-portfolio-name
git push heroku main
heroku open
```

### Option 4: Deploy to Railway

1. Create account at [Railway.app](https://railway.app)

2. Click "New Project" → "Deploy from GitHub repo"

3. Select your repository

4. Railway will auto-detect Flask and deploy

5. Your site will be live at: `https://your-app.railway.app`

## 📁 Project Structure

```
Online_portfolio/
│
├── app.py                  # Main Flask application
├── requirements.txt        # Python dependencies
├── Procfile               # Heroku deployment config
├── render.yaml            # Render deployment config
├── README.md              # This file
│
├── templates/             # HTML templates
│   ├── base.html         # Base template with navigation
│   ├── index.html        # Home page
│   ├── about.html        # About page
│   ├── projects.html     # Projects page
│   ├── contact.html      # Contact page
│   └── 404.html          # Error page
│
└── static/               # Static files
    ├── css/
    │   └── style.css     # Main stylesheet
    ├── js/
    │   └── main.js       # JavaScript interactions
    └── images/           # Your images (add profile pic here)
```

## 🎨 Customization Tips

### Change Color Scheme

Edit the CSS variables in `static/css/style.css`:

```css
:root {
    --primary-color: #6366f1;      /* Change to your color */
    --secondary-color: #8b5cf6;    /* Change to your color */
    --accent-color: #ec4899;       /* Change to your color */
}
```

### Add Your Profile Picture

1. Add your image to `static/images/profile.jpg`

2. Update the profile section in templates to use:
```html
<img src="{{ url_for('static', filename='images/profile.jpg') }}" alt="Profile">
```

### Add More Projects

Simply add more project objects to the `projects` list in `app.py`:

```python
'projects': [
    {
        'title': 'Project Name',
        'description': 'Description here',
        'technologies': ['Tech1', 'Tech2'],
        'github': 'https://github.com/...',
        'demo': 'https://...'
    }
]
```

## 🔒 Environment Variables (Production)

For production, set the following environment variables:

```bash
FLASK_ENV=production
SECRET_KEY=your-secret-key-here
```

Update `app.py` to use environment variables:

```python
import os
from dotenv import load_dotenv

load_dotenv()
app.secret_key = os.getenv('SECRET_KEY', 'fallback-secret-key')
```

## 📧 Contact Form Setup (Optional)

To make the contact form actually send emails, you can:

1. **Use EmailJS** (recommended for frontend):
   - Sign up at [EmailJS.com](https://www.emailjs.com/)
   - Add their JavaScript SDK
   - Configure email templates

2. **Use Flask-Mail** (backend solution):
```bash
pip install Flask-Mail
```

Add to `app.py`:
```python
from flask_mail import Mail, Message

app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = os.getenv('MAIL_USERNAME')
app.config['MAIL_PASSWORD'] = os.getenv('MAIL_PASSWORD')

mail = Mail(app)
```

## 🐛 Troubleshooting

### Port already in use
```bash
# Change port in app.py
app.run(debug=True, port=5001)
```

### Module not found
```bash
pip install -r requirements.txt --upgrade
```

### Static files not loading
- Clear browser cache
- Check file paths in templates
- Ensure static folder is in correct location

## 📝 License

This project is open source and available for personal and commercial use.

## 🤝 Contributing

Feel free to fork this project and customize it for your own portfolio!

## 👤 Author

**Your Name**
- Website: [your-portfolio-url.com]
- GitHub: [@yourusername](https://github.com/yourusername)
- LinkedIn: [your-linkedin](https://linkedin.com/in/yourusername)

## ⭐ Show your support

Give a ⭐️ if this project helped you!

---

**Happy Coding! 🚀**
