# 🛒 ShopKart – Online Shopping Website

ShopKart is a Django-based online shopping web application that provides users with a simple and convenient shopping experience. Users can explore product collections, view product details, manage their shopping cart, and maintain a list of favourite products.

## 🚀 Features

- **User Authentication:** User registration and login.
- **Product Collections:** Browse products by category.
- **Product Details:** View individual product information.
- **Shopping Cart:** Add and manage products in the cart.
- **Favourites:** Save favourite products for later.
- **Responsive UI:** User-friendly shopping interface.
- **Database Integration:** Store and manage application data using MySQL.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Django | Web framework |
| MySQL | Database |
| HTML5 | Web page structure |
| CSS3 | Styling |
| JavaScript | Frontend interactions |
| Bootstrap | Responsive UI |

## 📂 Project Structure

```text
ShopKart/
│
├── shop/
│   ├── migrations/
│   ├── static/
│   │   └── css/
│   ├── templates/
│   │   └── Shop/
│   ├── admin.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── siva_project/
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── static/
│   └── uploads/
│
├── manage.py
├── Pipfile
└── README.md
```

## ⚙️ Installation and Setup

Follow these steps to run ShopKart locally.

### 1. Clone the repository

```bash
git clone https://github.com/sivanantham-m264/ShopKart.git
```

### 2. Navigate to the project directory

```bash
cd ShopKart
```

### 3. Install Pipenv

```bash
pip install pipenv
```

### 4. Install project dependencies

```bash
pipenv install
```

### 5. Activate the virtual environment

```bash
pipenv shell
```

### 6. Configure the database

- Install and start MySQL Server.
- Create a MySQL database for ShopKart.
- Configure your database name, username, password, and Django secret key in your local environment/settings configuration.

**Note:** Never share your database password or Django secret key publicly.

### 7. Apply database migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Create a superuser (optional)

```bash
python manage.py createsuperuser
```

### 9. Run the development server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## 🎯 Project Objective

The main objective of ShopKart is to develop an online shopping platform using Django and MySQL while gaining practical experience in backend development, database management, user authentication, and frontend integration.

## 👨‍💻 Developer

**Sivanantham M**

- GitHub: [sivanantham-m264](https://github.com/sivanantham-m264)
- Project: [ShopKart Repository](https://github.com/sivanantham-m264/ShopKart)

---

⭐ If you find this project interesting, feel free to explore the repository!
