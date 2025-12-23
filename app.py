from flask import Flask, render_template, request, flash, redirect, url_for
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-change-this-in-production'

# Portfolio Data
portfolio_data = {
    'name': 'Lena Mathew',
    'title': 'Full Stack Developer',
    'email': 'lena.matjames@gmail.com',
    'phone': '+91 8593918052',
    'location': 'Kerala, India',
    'github': 'https://github.com/lenamathew?tab=repositories',
    'linkedin': 'https://www.linkedin.com/in/lena-mathew-6278842a8/',
    'about': '''I am a passionate Full Stack Developer with experience in building 
    modern web applications. I love creating elegant solutions to complex problems 
    and am always eager to learn new technologies.''',
    
    'skills': [
        {'name': 'React', 'level': 90, 'icon': 'devicon-react-original colored'},
        {'name': 'Flutter', 'level': 85, 'icon': 'devicon-flutter-plain colored'},
        {'name': 'Java', 'level': 85, 'icon': 'devicon-java-plain colored'},
        {'name': 'Python', 'level': 80, 'icon': 'devicon-python-plain colored'},
        {'name': 'C/C++', 'level': 85, 'icon': 'devicon-cplusplus-plain colored'},
        {'name': 'PHP', 'level': 80, 'icon': 'devicon-php-plain colored'},
        {'name': 'MySQL', 'level': 85, 'icon': 'devicon-mysql-plain colored'},
        {'name': 'HTML/CSS', 'level': 90, 'icon': 'devicon-html5-plain colored'},
        {'name': 'JavaScript', 'level': 85, 'icon': 'devicon-javascript-plain colored'},
        {'name': 'Git/GitHub', 'level': 80, 'icon': 'devicon-github-original colored'}
    ],
    
    'education': [
        {
            'degree': 'Bachelor of Computer Applications (BCA)',
            'institution': 'Rajagiri College of Management and Applied Sciences',
            'year': '2022 - 2025',
            'description': 'Focused on software development, web technologies, mobile app development, and artificial intelligence.'
        },
        {
            'degree': 'High School Diploma',
            'institution': 'Bhavans Adarsha Vidyalaya',
            'year': '2004 - 2022',
            'description': 'Completed secondary education with focus on computer science and mathematics.'
        }
    ],
    
    'projects': [
        {
            'title': 'Online Video Game Store',
            'description': 'A full-featured e-commerce platform for video games built with React and MySQL. Features include user authentication, game catalog browsing, shopping cart, and secure checkout process.',
            'technologies': ['React', 'MySQL', 'JavaScript', 'HTML/CSS'],
            'github': 'https://github.com/lenamathew/online_video_game_store',
            'demo': '#',
            'image': 'images/projects/videogame.jpg'
        },
        {
            'title': 'Online Housekeeping Service',
            'description': 'A comprehensive web application for managing housekeeping services. Users can book services, schedule appointments, and manage service requests with an intuitive interface.',
            'technologies': ['React', 'MySQL', 'PHP', 'JavaScript'],
            'github': 'https://github.com/lenamathew/Online_Housekeeping_Service',
            'demo': '#',
            'image': 'images/projects/housekeeping.jpg'
        },
        {
            'title': 'Collaborative Mobile App',
            'description': 'A mobile application built with Flutter for team collaboration and project management. Features real-time updates, task tracking, and seamless communication between team members.',
            'technologies': ['Flutter', 'Dart', 'Firebase', 'Mobile Development'],
            'github': 'https://github.com/lenamathew/Final_Collab_Project_App',
            'demo': '#',
            'image': 'images/projects/mobile-app.jpg'
        },
        {
            'title': 'AI Assistant',
            'description': 'An intelligent AI-powered assistant application that helps users with various tasks using natural language processing and machine learning algorithms.',
            'technologies': ['Python', 'AI/ML', 'NLP', 'API Integration'],
            'github': 'https://github.com/lenamathew/Ai_Assistant',
            'demo': '#',
            'image': 'images/projects/ai-assistant.jpg'
        },
        {
            'title': 'Portfolio Website',
            'description': 'A responsive portfolio website built with Flask to showcase projects and skills with modern design and smooth animations.',
            'technologies': ['Flask', 'Python', 'HTML5', 'CSS3', 'JavaScript'],
            'github': 'https://github.com/lenamathew/portfolio',
            'demo': '#',
            'image': 'projects/portfolio.jpg'
        }
    ],
    
    'achievements': [
        'Developed multiple full-stack web applications using React, PHP, and MySQL',
        'Built cross-platform mobile application using Flutter and Firebase',
        'Created an AI-powered assistant using Python and machine learning',
        'Completed Bachelor of Computer Applications at Rajagiri College (2022-2025)',
        'Proficient in multiple programming languages including Java, C/C++, PHP, and Python'
    ]
}

@app.route('/')
def home():
    return render_template('index.html', data=portfolio_data)

@app.route('/about')
def about():
    return render_template('about.html', data=portfolio_data)

@app.route('/projects')
def projects():
    return render_template('projects.html', data=portfolio_data)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        subject = request.form.get('subject')
        message = request.form.get('message')
        
        # In a real application, you would send an email or store in database
        # For now, we'll just flash a success message
        if name and email and message:
            flash('Thank you for your message! I will get back to you soon.', 'success')
            return redirect(url_for('contact'))
        else:
            flash('Please fill in all required fields.', 'error')
    
    return render_template('contact.html', data=portfolio_data)

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html', data=portfolio_data), 404

if __name__ == '__main__':
    app.run(debug=True)
