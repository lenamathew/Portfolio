# 🎨 Customization Guide for Your Portfolio

## Personal Information

### 1. Update Your Details in `app.py`

Find the `portfolio_data` dictionary and replace with your information:

```python
portfolio_data = {
    'name': 'John Doe',                    # Your full name
    'title': 'Full Stack Developer',        # Your job title/role
    'email': 'john.doe@example.com',       # Your email
    'phone': '+1 234 567 8900',            # Your phone number
    'location': 'New York, USA',           # Your location
    'github': 'https://github.com/johndoe', # Your GitHub profile
    'linkedin': 'https://linkedin.com/in/johndoe', # Your LinkedIn
    'about': 'Write your bio here...',     # About yourself (2-3 sentences)
}
```

## Skills Section

### 2. Add/Update Your Skills

```python
'skills': [
    {'name': 'Python', 'level': 90},        # level: 0-100
    {'name': 'JavaScript', 'level': 85},
    # Add more skills...
]
```

**Tips:**
- Be honest about skill levels
- Include 6-12 skills for best display
- Group similar technologies

## Education Section

### 3. Update Education History

```python
'education': [
    {
        'degree': 'Bachelor of Computer Science',
        'institution': 'MIT',
        'year': '2020 - 2024',
        'description': 'Relevant coursework and achievements'
    },
    # Add more education entries...
]
```

## Projects Section

### 4. Showcase Your Projects

```python
'projects': [
    {
        'title': 'E-Commerce Platform',
        'description': 'Brief description (2-3 sentences)',
        'technologies': ['React', 'Node.js', 'MongoDB'],
        'github': 'https://github.com/yourusername/project',
        'demo': 'https://project-demo.com'  # Or '#' if no demo
    },
    # Add 3-6 projects for best display
]
```

**Tips:**
- Focus on your best 4-6 projects
- Include diverse technology stacks
- Provide live demos when possible
- Use clear, concise descriptions

## Achievements Section

### 5. Add Your Achievements

```python
'achievements': [
    'Won 1st place in University Hackathon 2023',
    'Published research paper on AI',
    # Add 3-5 key achievements
]
```

## Design Customization

### 6. Change Color Scheme

Edit `static/css/style.css` - find the `:root` variables:

```css
:root {
    --primary-color: #6366f1;      /* Main brand color */
    --secondary-color: #8b5cf6;    /* Secondary accent */
    --accent-color: #ec4899;       /* Highlight color */
}
```

**Popular Color Schemes:**

1. **Blue Tech:**
   - Primary: `#3b82f6`
   - Secondary: `#2563eb`
   - Accent: `#60a5fa`

2. **Purple Modern:**
   - Primary: `#8b5cf6`
   - Secondary: `#7c3aed`
   - Accent: `#a78bfa`

3. **Green Fresh:**
   - Primary: `#10b981`
   - Secondary: `#059669`
   - Accent: `#34d399`

4. **Orange Energy:**
   - Primary: `#f97316`
   - Secondary: `#ea580c`
   - Accent: `#fb923c`

### 7. Change Fonts

Replace the Google Font import in `templates/base.html`:

```html
<!-- Current: Poppins -->
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@300;400;500;600;700&display=swap" rel="stylesheet">

<!-- Alternative: Inter -->
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">

<!-- Alternative: Roboto -->
<link href="https://fonts.googleapis.com/css2?family=Roboto:wght@300;400;500;700&display=swap" rel="stylesheet">
```

Then update in CSS:
```css
body {
    font-family: 'Inter', sans-serif;  /* Change font name */
}
```

## Adding Your Photo

### 8. Add Profile Picture

**Option 1: Use Your Image**
1. Save your photo as `profile.jpg` in `static/images/`
2. Update `templates/index.html` and `templates/about.html`:

Replace:
```html
<div class="profile-img">
    <i class="fas fa-user"></i>
</div>
```

With:
```html
<div class="profile-img">
    <img src="{{ url_for('static', filename='images/profile.jpg') }}" alt="Profile">
</div>
```

3. Update CSS in `style.css`:
```css
.profile-img img,
.about-img img {
    width: 100%;
    height: 100%;
    object-fit: cover;
    border-radius: 50%;
}
```

**Option 2: Use Avatar Service**
Use services like:
- Gravatar: `https://www.gravatar.com/avatar/YOUR_EMAIL_HASH`
- UI Avatars: `https://ui-avatars.com/api/?name=Your+Name&size=300&background=6366f1&color=fff`

## Social Media Links

### 9. Update Social Links

In `app.py`, update:
```python
'github': 'https://github.com/YOUR_USERNAME',
'linkedin': 'https://linkedin.com/in/YOUR_PROFILE',
```

**Add More Social Links** (optional):

1. In `app.py`, add to `portfolio_data`:
```python
'twitter': 'https://twitter.com/YOUR_HANDLE',
'instagram': 'https://instagram.com/YOUR_HANDLE',
```

2. In templates (`base.html`, `index.html`, `contact.html`), add:
```html
<a href="{{ data.twitter }}" target="_blank" aria-label="Twitter">
    <i class="fab fa-twitter"></i>
</a>
<a href="{{ data.instagram }}" target="_blank" aria-label="Instagram">
    <i class="fab fa-instagram"></i>
</a>
```

## Background Effects

### 10. Customize Particles (Optional)

In `static/js/main.js`, find the particles section and adjust:

```javascript
// Change number of particles (line 80)
for (let i = 0; i < 50; i++) {  // Change 50 to your preferred number

// Change particle size (line 84)
particle.style.width = Math.random() * 5 + 2 + 'px';  // Adjust size range

// Change particle color (line 87)
particle.style.background = `rgba(99, 102, 241, ${Math.random() * 0.5})`;
// Change RGB values to match your color scheme
```

### 11. Disable Effects

**Disable Typing Effect:**
Comment out in `static/js/main.js` (around line 150):
```javascript
// const heroTitle = document.querySelector('.hero-title');
// ... (comment out entire section)
```

**Disable Cursor Follower:**
Comment out in `static/js/main.js` (around line 170):
```javascript
// const cursor = document.createElement('div');
// ... (comment out entire section)
```

**Disable Particles:**
Comment out in `static/js/main.js` (around line 70):
```javascript
// if (particlesContainer) { ... }
```

## Content Tips

### Writing Effective Descriptions

**About Section:**
- Keep it 2-4 sentences
- Mention your passion/specialty
- Include what you're looking for (job, freelance, etc.)

**Project Descriptions:**
- Start with what it does
- Mention the problem it solves
- Keep it under 3 sentences

**Skills:**
- List 8-12 core skills
- Be honest about proficiency levels
- Update regularly as you learn

## Testing Checklist

Before deploying:

- [ ] All personal information updated
- [ ] All links working (GitHub, LinkedIn, etc.)
- [ ] Contact form tested
- [ ] Responsive design checked on mobile
- [ ] Colors match your brand
- [ ] No placeholder text remaining
- [ ] Projects have correct links
- [ ] Photos/images loading correctly
- [ ] Social media links verified

## Common Mistakes to Avoid

1. **Don't** leave placeholder text like "Your Name"
2. **Don't** use broken links
3. **Don't** exaggerate skill levels
4. **Don't** include too many projects (4-6 is ideal)
5. **Don't** forget to test on mobile devices
6. **Don't** use low-quality images
7. **Don't** forget to update the secret key for production

## Need Help?

- Check `README.md` for deployment guides
- Check `QUICKSTART.md` for setup instructions
- Test locally before deploying: `python app.py`
- View at: `http://localhost:5000`

---

**Remember:** Your portfolio is a reflection of you. Keep it updated and professional! ✨
