# Smart Attendance System - Academic / Practice Project

> B.Tech final-year level practice project for learning. Not deployed in any institution.

## Overview
An automated attendance concept that identifies students by face recognition, with a QR-code fallback, and generates class attendance reports.

## Problem
Manual attendance is slow, error-prone and easy to proxy. Colleges need a faster, verifiable way to record presence.

## Features
- Student enrolment with face samples
- Face detection and recognition to mark attendance
- QR fallback for low-light or camera issues
- Daily/weekly attendance reports and CSV export
- Admin dashboard for classes and subjects

## Tech stack
Python, OpenCV, face-recognition/dlib concepts, Flask, MySQL, HTML/CSS/JavaScript

## Architecture
Camera -> OpenCV face detection -> embedding match against enrolled students -> Flask API -> MySQL attendance records -> report dashboard. attendance.py contains the starter marking logic.

## Setup
1. Clone the repository.
2. Run the starter logic: python attendance.py
3. For the full version: pip install flask opencv-python face-recognition, configure MySQL, then run the Flask app.

## Future scope
- Liveness and anti-spoofing checks
- Mobile app for teachers
- Cloud deployment with role-based access and audit logs
