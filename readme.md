🌦️ SkyCast: Neo-Glassmorphism Weather Engine
SkyCast is a high-performance, real-time weather tracking application built with Django 6.0. It combines modern "Cyberpunk" aesthetics with robust backend logic to provide instant meteorological data for any location on Earth.

🚀 Live Demo
Check out the live application here: http://killswitch.pythonanywhere.com

📖 Project Overview
As a Computer Science student, I developed SkyCast to bridge the gap between academic theory and production-grade deployment. The project focuses on:

Asynchronous API Consumption: Fetching real-time data from global weather providers.

Modern UI/UX: Implementing a Neo-Glassmorphism design language using advanced CSS blur and transparency effects.

Production Deployment: Navigating the complexities of Linux-based hosting environments.

🛠️ Tech Stack
Backend: Python, Django 6.0 (MTV Architecture)

Frontend: HTML5, CSS3 (Custom Glassmorphism), JavaScript

Server/Hosting: PythonAnywhere (WSGI configuration)

Environment: Virtualenv, Pip, Linux Bash

🧠 Challenges & Professional Growth
Every developer hits roadblocks; here is how I navigated the most critical ones during this project:

1. The Deployment "MIME" Mystery
Problem: Upon deployment, the site lost all styling despite the CSS file being present in the repository.

Technical Insight: I discovered that production web servers require a separate static file handling layer. The browser was receiving HTML error pages instead of CSS (MIME type mismatch).

Resolution: I implemented a centralized STATIC_ROOT, utilized the collectstatic command, and correctly mapped the static directory in the server's Web Tab.

2. WSGI & Project Architecture
Problem: Code updates were not reflecting on the live server.

Technical Insight: I learned that the WSGI (Web Server Gateway Interface) acts as the critical link between the server and Django.

Resolution: I manually reconfigured the .wsgi entry point to align with my project’s core.settings, ensuring the server was looking at the correct configuration folder.

3. URL Routing Logic
Problem: Navigating to the root URL resulted in a 404 "Page Not Found."

Resolution: I mastered Django’s URL distribution system, using include() to link the project-level urls.py with the app-level logic, creating a seamless entry point for users.

📈 Key Learnings
Server Management: Gained proficiency in managing Python environments and troubleshooting via the Linux terminal (Bash/Nano).

Production Security: Configured ALLOWED_HOSTS and managed DEBUG modes for secure deployment.

Architecture: Deepened understanding of how Django handles static assets vs. dynamic templates.

⚙️ Installation & Setup (Local)
Clone the repository:

Bash
git clone https://github.com/your-username/skycast-weather.git
Create a virtual environment:

Bash
python -m venv env
source env/bin/activate  # On Windows: env\Scripts\activate
Install dependencies:

Bash
pip install -r requirements.txt
Run migrations:

Bash
python manage.py migrate
Start the server:

Bash
python manage.py runserver
👨‍💻 Author:Muhammad Sami
Student Developer

Current Program: Associate Degree Program (ADP) in Computer Science (1st Semester)

University: Capital University of Science and Technology (CUST)

Aspiration: Future AI/ML Engineer