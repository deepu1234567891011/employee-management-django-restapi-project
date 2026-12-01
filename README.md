# Employee Management System – Django REST Framework

## Project Overview

The Employee Management System is a backend application developed using Python, Django, Django REST Framework, and MySQL. It is used to manage employee details, departments, attendance, and leave requests through REST APIs.

The main purpose of this project is to make employee-related data easy to manage and provide APIs that can be connected with a frontend application.

## Technologies Used

- Python
- Django
- Django REST Framework (DRF)
- MySQL
- Django ORM
- JWT Authentication
- django-filter
- drf-spectacular
- Swagger UI
- ReDoc
- Postman / API Testing Tool

## Modules

### 1. Department Management
- Create new departments.
- View department details.
- Update department information.
- Delete departments.

### 2. Employee Management
- Add new employees.
- View employee details.
- Update employee information.
- Delete employee records.
- Upload employee profile images.

### 3. Attendance Management
- Create attendance records.
- View employee attendance.
- Update attendance details.
- Delete attendance records.
- Maintain check-in and check-out details.

### 4. Leave Management
- Submit leave requests.
- View leave request details.
- Update leave information.
- Manage leave request status.

## Concepts Implemented

### Django and Database
- Django project and app setup.
- MySQL database connection.
- Models and database migrations.
- Django ORM operations.
- Model relationships using Foreign Keys.
- Django Admin Panel.

### Django REST Framework
- Serializers for converting Python objects into JSON.
- Function-Based API Views.
- Class-Based API Views.
- Generic Views.
- ModelViewSets.
- Routers for API URL configuration.
- CRUD operations (GET, POST, PUT, PATCH, DELETE).

### API Features
- JWT Authentication.
- Login API and token generation.
- Permissions and access control.
- Filtering employee records.
- Searching employee details.
- Ordering employee data.
- Pagination for employee records.
- API throttling to control request limits.
- Image and file uploads.

### API Documentation
- OpenAPI Schema generation.
- Swagger UI integration.
- ReDoc integration.

## API Testing

All APIs were tested using an API testing tool. Different HTTP methods were used to check CRUD operations, authentication, filtering, searching, pagination, and other API features.

## Database

MySQL is used to store employee-related information. Django ORM is used to perform database operations without writing SQL queries for every operation.

## Project Objective

The objective of this project is to understand backend development using Django REST Framework and learn how to build, manage, secure, and test REST APIs.

## Future Improvements

- Integrate a React.js frontend.
- Add role-based access for different users.
- Improve API security.
- Deploy the application to a cloud platform.

## Author

Developed as a learning project to practice Python backend development and Django REST Framework.
