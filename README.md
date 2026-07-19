#DJANGO WITH TAILWIND CSS 
#CRUD opertaion that ca add task, list, update, and delete ,it is implementing is_task is completed then green and if not it is blank 

#STEPS 
python -m venv env
source env/scripts/activate
pip install django
django-admin startproject TodoManager
python manage.py startapp todoapp
python manage.py runserver 
python manage.py migrate
python manage.py makemigrations
python manage.py createsuperuser

'''
THIS usages your daily activity routine ,for todo , and at last check if That task is done or undone,to monitor your Doings.

'''
