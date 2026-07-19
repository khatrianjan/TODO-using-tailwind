# 📝 Django Todo App using Tailwind CSS

A modern and responsive **Todo List Application** built with **Django** and **Tailwind CSS**. This project demonstrates how to build a clean CRUD (Create, Read, Update, Delete) application with an elegant user interface using Django's powerful backend and Tailwind CSS utility classes.

> A great beginner-friendly project for learning Django CRUD operations and Tailwind CSS integration.

---

## ✨ Features

- ✅ Create new tasks
- 📋 View all tasks
- ✏️ Update existing tasks
- 🗑️ Delete tasks
- ✔️ Mark tasks as completed
- 📱 Responsive UI
- 🎨 Modern interface built with Tailwind CSS
- ⚡ Fast and lightweight
- 💾 SQLite database
- 🔒 Django CSRF protection

---

## 📸 Screenshots

> Add screenshots after uploading them to the repository.

| Home | Add Task | Edit Task |
|------|----------|-----------|
| ![Home](screenshots/home.png) | ![Add](screenshots/add-task.png) | ![Edit](screenshots/edit-task.png) |

---

## 🛠️ Tech Stack

- Python 3.x
- Django
- Tailwind CSS
- HTML5
- SQLite3

---

## 📂 Project Structure

```text
TODO-using-tailwind/
│
├── todo/
│   ├── migrations/
│   ├── templates/
│   ├── static/
│   ├── models.py
│   ├── views.py
│   ├── urls.py
│   └── forms.py
│
├── project/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
│
├── manage.py
├── db.sqlite3
├── requirements.txt
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/khatrianjan/TODO-using-tailwind.git
```

### 2. Move into the Project Directory

```bash
cd TODO-using-tailwind
```

### 3. Create a Virtual Environment

### Windows

```bash
python -m venv env
env\Scripts\activate
```

### Linux/macOS

```bash
python3 -m venv env
source env/bin/activate
```

---

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

If the project doesn't include a `requirements.txt` file:

```bash
pip install django
```

---

### 5. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

---

### 6. Run the Development Server

```bash
python manage.py runserver
```

Visit:

```
http://127.0.0.1:8000/
```

---

## 🎯 How to Use

1. Open the application.
2. Add a new task.
3. Edit task details whenever needed.
4. Mark tasks as completed.
5. Delete tasks you no longer need.

---

## 📚 Learning Objectives

This project helps you understand:

- Django Project Structure
- Django Models
- Django CRUD Operations
- Django Views
- URL Routing
- Django Templates
- Forms
- Static Files
- Tailwind CSS Integration
- Template Inheritance
- Database Migrations

---

## 🔄 Application Workflow

```text
Start
   │
   ▼
Create Task
   │
   ▼
View Task List
   │
   ├────────► Edit Task
   │
   ├────────► Complete Task
   │
   └────────► Delete Task
```

---

## 🌟 Future Improvements

- 🔐 User Authentication
- 👤 Individual User Todos
- 📅 Due Dates
- 🏷️ Categories
- ⭐ Task Priority
- 🔍 Search Tasks
- 📊 Dashboard
- 🌙 Dark Mode
- 📱 Mobile-friendly Animations
- 📌 Drag and Drop Task Ordering

---

## 🤝 Contributing

Contributions are always welcome!

1. Fork the repository

2. Create a new branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Add new feature"
```

4. Push your branch

```bash
git push origin feature-name
```

5. Open a Pull Request

---

## ⭐ Show Your Support

If you found this project helpful, please consider giving it a ⭐ on GitHub.

---

## 👨‍💻 Author

**Anjan Khatri**

- GitHub: https://github.com/khatrianjan

---

## 📄 License

This project is licensed under the **MIT License**.

---

## 🙏 Acknowledgements

- Django Documentation
- Tailwind CSS Documentation
- Python Community

---

### Happy Coding! 🚀
