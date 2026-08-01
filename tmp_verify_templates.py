import os
os.chdir(r'c:\Users\Saisrija\Desktop\hackathon - Copy (5)\hackathon - Copy (4)\hackathon - Copy (3)\hackathon - Copy (2)\hackathon - Copy (1)\hackathon - Copy')
from app import app
from flask import render_template
with app.test_request_context('/'):
    home = render_template('home.html', title='Home', current_lang='en', translations={}, result=None)
    login = render_template('login.html', title='Login', current_lang='en', translations={}, form=None, error=None)
    print('render_home_ok', 'sidebar' in home and 'page-hero' in home)
    print('render_login_ok', 'sidebar' in login and 'page-hero' in login)
