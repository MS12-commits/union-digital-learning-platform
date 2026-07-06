# Digital Learning Platform

A full-stack digital learning platform built with Node.js, Express, and MySQL/PostgreSQL.

## Features
- User Authentication (JWT)
- Role-based access: Admin, Teacher, Student
- Course Management
- RESTful API
- Secure with Helmet, CORS, Rate Limiting
- File uploads ready
- Responsive HTML frontend

## Setup
1. Clone or unzip the project
2. Copy `.env.example` to `.env` and configure
3. Run setup.sql to create database
4. `npm install`
5. `npm start`

## API Endpoints
- POST /api/auth/register
- POST /api/auth/login

## Hosting
Ready for Render, Railway, etc. Use Procfile for Heroku-like: `web: node server.js`

## Documentation
See inline comments and this README for more.