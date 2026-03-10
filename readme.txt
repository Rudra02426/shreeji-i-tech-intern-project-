downloded tailwind css library for offline login

for project building must run
npx tailwindcss -i ./static/src/input.css -o ./static/css/style.css --watch

---for load css continusly----

steps to create project:-

python startproject pyquiz
python startapp quiz
python manage.py run server
python manage.py makemigrations
python manage.py migrate




connect xampp:::


create database in xampp "pyquiz"

if 1st time run project
run in cmd to installsqlclient 
1 pip install pymysql
2 pip install mysqlclient


connect with settings.py 


change database congif::: 
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'pyquiz',
        'USER': 'root',
        'PASSWORD': '',
        'HOST': '127.0.0.1',
        'PORT': '3306',
    }
}

### added script 
management/
    __init__.py
    commands/
        __init__.py
        seed_quiz.py
python manage.py seed_quiz








xampp without gui :::::::::::::

install mysql as a service----------

mysqld --install

then run------------------for start service

D:\xampp\mysql\bin>net start mysql

------------------for stop service

D:\xampp\mysql\bin>net stop mysql


started mysql-------

D:\xampp\mysql\bin>mysql -u root -p



mariadb starts>>>>>>>>>>>>

MariaDB [(none)]> CREATE DATABASE pyquiz
    -> CHARACTER SET utf8mb4
    -> COLLATE utf8mb4_unicode_ci;
Query OK, 1 row affected (0.006 sec)

MariaDB [(none)]>
MariaDB [(none)]> SHOW DATABASES;
+--------------------+
| Database           |
+--------------------+
| admin              |
| freshmartx         |
| information_schema |
| mysql              |
| performance_schema |
| phpmyadmin         |
| pyquiz             |
| test               |
+--------------------+
8 rows in set (0.002 sec)



MariaDB [(none)]>USE myquiz;


MariaDB [mysql]> SHOW TABLES:


