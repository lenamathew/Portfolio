# 📧 Complete Setup Guide: Email, GitHub & Profile Picture

## 1️⃣ Add Your Profile Picture

### Steps I've done for you:
- Your image needs to be saved to `d:\Online_portfolio\static\images\profile.jpg`

### Please do manually:
1. Save the image you showed me as `profile.jpg`  
2. Place it in: `d:\Online_portfolio\static\images\profile.jpg`

### Then I'll update the templates to show it!

---

## 2️⃣ Setup Gmail to Receive Contact Form Messages

### Method 1: Using EmailJS (Easiest - No Backend Code Needed)

**Step 1: Create EmailJS Account**
1. Go to [https://www.emailjs.com/](https://www.emailjs.com/)
2. Sign up for free account (supports 200 emails/month)
3. Verify your email

**Step 2: Add Email Service**
1. Go to Email Services
2. Click "Add New Service"
3. Select "Gmail"
4. Connect your Gmail account (lena.matjames@gmail.com)

**Step 3: Create Email Template**
1. Go to Email Templates
2. Click "Create New Template"
3. Use this template:

```
Subject: New Contact from Portfolio - {{from_name}}

From: {{from_name}}
Email: {{from_email}}
Subject: {{subject}}

Message:
{{message}}

---
Sent from your portfolio contact form
```

4. Save template and note the **Template ID**

**Step 4: Get Your Keys**
- Note your **Service ID**
- Note your **Template ID**
- Get your **Public Key** from Account > API Keys

**Step 5: Update contact.html**

Add this before the closing `</body>` tag in `templates/contact.html`:

```html
<!-- EmailJS SDK -->
<script type="text/javascript" src="https://cdn.jsdelivr.net/npm/@emailjs/browser@3/dist/email.min.js"></script>
<script type="text/javascript">
    (function(){
        emailjs.init("YOUR_PUBLIC_KEY"); // Replace with your public key
    })();
</script>

<script>
document.querySelector('.contact-form').addEventListener('submit', function(e) {
    e.preventDefault();
    
    const submitBtn = this.querySelector('button[type="submit"]');
    const originalText = submitBtn.innerHTML;
    submitBtn.disabled = true;
    submitBtn.innerHTML = '<i class="fas fa-spinner fa-spin"></i> Sending...';
    
    emailjs.sendForm('YOUR_SERVICE_ID', 'YOUR_TEMPLATE_ID', this)
        .then(function() {
            alert('Message sent successfully! I will get back to you soon.');
            document.querySelector('.contact-form').reset();
            submitBtn.disabled = false;
            submitBtn.innerHTML = originalText;
        }, function(error) {
            alert('Failed to send message. Please try again or email me directly.');
            submitBtn.disabled = false;
            submitBtn.innerHTML = originalText;
        });
});
</script>
```

Replace:
- `YOUR_PUBLIC_KEY` with your EmailJS public key
- `YOUR_SERVICE_ID` with your service ID
- `YOUR_TEMPLATE_ID` with your template ID

---

### Method 2: Using Flask-Mail (Backend Solution)

**Step 1: Install Flask-Mail**
```bash
pip install Flask-Mail
```

**Step 2: Enable Gmail App Password**
1. Go to Google Account settings
2. Security > 2-Step Verification (enable it)
3. Security > App passwords
4. Generate app password for "Mail"
5. Save the 16-character password

**Step 3: Update app.py**

Add imports:
```python
from flask_mail import Mail, Message
import os
```

Add configuration:
```python
app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'lena.matjames@gmail.com'
app.config['MAIL_PASSWORD'] = 'your-16-char-app-password'  # Use app password
app.config['MAIL_DEFAULT_SENDER'] = 'lena.matjames@gmail.com'

mail = Mail(app)
```

Update contact route:
```python
@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        subject = request.form.get('subject')
        message = request.form.get('message')
        
        if name and email and message:
            try:
                msg = Message(
                    subject=f'Portfolio Contact: {subject or "No Subject"}',
                    recipients=['lena.matjames@gmail.com'],
                    body=f'''
New message from your portfolio:

From: {name}
Email: {email}
Subject: {subject}

Message:
{message}

---
Sent from your portfolio contact form
                    '''
                )
                mail.send(msg)
                flash('Thank you for your message! I will get back to you soon.', 'success')
                return redirect(url_for('contact'))
            except Exception as e:
                flash('Sorry, there was an error sending your message. Please email me directly.', 'error')
        else:
            flash('Please fill in all required fields.', 'error')
    
    return render_template('contact.html', data=portfolio_data)
```

---

## 3️⃣ Push Your Projects to GitHub

### Step 1: Check Current Folders
First, let's see where your projects are:

```bash
# Open PowerShell and check
dir
```

Find the folder containing your projects.

### Step 2: For Each Project (Video Game Store)

```bash
# Navigate to your video game store folder
cd "path\to\your\videogamestore"

# Initialize git (if not already)
git init

# Add all files
git add .

# Commit
git commit -m "Initial commit - Online Video Game Store"

# Create repository on GitHub first (go to github.com)
# Then link and push:
git remote add origin https://github.com/lenamathew/videogamestore.git
git branch -M main
git push -u origin main
```

### Step 3: For Housekeeping Service

```bash
# Navigate to housekeeping project
cd "path\to\your\housekeeping"

# Initialize git
git init

# Add files
git add .

# Commit
git commit -m "Initial commit - Online Housekeeping Service"

# Create repo on GitHub, then:
git remote add origin https://github.com/lenamathew/housekeeping-service.git
git branch -M main
git push -u origin main
```

### Step 4: For Portfolio

```bash
# Navigate to portfolio
cd d:\Online_portfolio

# Initialize git
git init

# Add files
git add .

# Commit
git commit -m "Initial commit - Portfolio Website"

# Create repo on GitHub, then:
git remote add origin https://github.com/lenamathew/portfolio.git
git branch -M main
git push -u origin main
```

### Creating Repositories on GitHub:

1. Go to [https://github.com/lenamathew](https://github.com/lenamathew)
2. Click "+" > "New repository"
3. Name it (e.g., "videogamestore", "housekeeping-service", "portfolio")
4. Make it Public
5. **Don't** initialize with README (you already have files)
6. Click "Create repository"
7. Copy the commands shown and run them

---

## 4️⃣ Update Portfolio with GitHub Links

Once you've pushed your projects, update `app.py`:

```python
'projects': [
    {
        'title': 'Online Video Game Store',
        'description': 'A full-featured e-commerce platform for video games built with React and MySQL. Features include user authentication, game catalog browsing, shopping cart, and secure checkout process.',
        'technologies': ['React', 'MySQL', 'JavaScript', 'HTML/CSS'],
        'github': 'https://github.com/lenamathew/videogamestore',  # Update this
        'demo': '#'
    },
    {
        'title': 'Online Housekeeping Service',
        'description': 'A comprehensive web application for managing housekeeping services. Users can book services, schedule appointments, and manage service requests with an intuitive interface.',
        'technologies': ['React', 'MySQL', 'PHP', 'JavaScript'],
        'github': 'https://github.com/lenamathew/housekeeping-service',  # Update this
        'demo': '#'
    },
    {
        'title': 'Portfolio Website',
        'description': 'A responsive portfolio website built with Flask to showcase projects and skills with modern design and smooth animations.',
        'technologies': ['Flask', 'Python', 'HTML5', 'CSS3', 'JavaScript'],
        'github': 'https://github.com/lenamathew/portfolio',  # Update this
        'demo': '#'
    }
]
```

---

## 5️⃣ GitHub Icon Already Points to Repositories!

Good news! Your GitHub link already points to the repositories section:
```python
'github': 'https://github.com/lenamathew?tab=repositories'
```

This means when someone clicks the GitHub icon in your portfolio, they'll see all your repositories!

---

## 📋 Quick Checklist

- [ ] Save profile picture to `static/images/profile.jpg`
- [ ] Choose email method (EmailJS or Flask-Mail)
- [ ] Setup EmailJS OR enable Gmail app password
- [ ] Update contact form with email configuration
- [ ] Find your project folders on your computer
- [ ] Create GitHub repositories for each project
- [ ] Push projects to GitHub
- [ ] Update `app.py` with real GitHub links
- [ ] Test everything!

---

## 🆘 Common Issues

**Git not installed?**
```bash
# Install Git for Windows from:
https://git-scm.com/download/win
```

**Can't find project folders?**
```bash
# Search your computer
dir /s videogamestore
dir /s housekeeping
```

**Git push asks for login?**
- Use your GitHub username
- For password, use a Personal Access Token (not your GitHub password)
- Create token at: GitHub > Settings > Developer settings > Personal access tokens

**EmailJS not working?**
- Check browser console for errors
- Verify all IDs are correct
- Make sure Gmail service is connected

---

## 💡 Pro Tips

1. **Add README.md to each project** before pushing:
```markdown
# Online Video Game Store

E-commerce platform for video games built with React and MySQL.

## Features
- User authentication
- Game catalog
- Shopping cart
- Checkout system

## Technologies
- React
- MySQL
- JavaScript
- HTML/CSS

## Setup
[Add installation instructions]
```

2. **Add .gitignore** to avoid pushing sensitive files:
```
node_modules/
.env
*.log
__pycache__/
```

3. **Test email locally** before deploying

4. **Keep sensitive info secure** - Never commit passwords or API keys!

---

Need help with any step? Just ask! 🚀
