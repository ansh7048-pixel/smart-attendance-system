# Smart Attendance System - Academic / Practice Project

> B.Tech final-year level practice project for learning. Not deployed in any institution.

## Problem
Manual attendance is slow and proxy-prone. This project explores automated attendance using face recognition with a QR-code fallback.

## Features
- Student enrolment with face samples
- Face detection and recognition to mark attendance
- QR fallback for low-light cases
- Daily/weekly attendance reports and CSV export
- Admin dashboard for classes and subjects

## Tech stack
Python, OpenCV, face-recognition/dlib concepts, Flask, MySQL, HTML/CSS/JavaScript

## Architecture
Camera -> OpenCV face detection -> embedding match against enrolled students -> Flask API -> MySQL attendance records -> report dashboard.

## Future scope
- Liveness/anti-spoofing checks
- Mobile app for teachers
- Cloud deployment and role-based access
