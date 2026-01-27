STUDENT SOCIETY PLATFORM
Development Roadmap & Technical Proposal
Open Source Project

1. Executive Summary
   This document outlines the development roadmap for the Student Society Platform, a web application
   designed to support our peer-to-peer learning system. The platform will allow students to explore available levels and badges, track achievements, and engage with the learning community.
   Pedagogical System Overview: Our learning approach is structured around progressive levels, each
   containing chapters with practical exercises. Students validate their knowledge through oral defenses with peer correctors randomly assigned by the administration. Upon successful validation, students earn digital badges. To advance to the next level, students must complete a mini-project presented to two correctors and serve as a corrector at least once — because teaching is learning.
   The project will be developed in four phases: a simple static version (V1), a Vue.js application with
   authentication (V2), a full-stack solution with Python backend and database (V3), and a modular plugin architecture (V4). All versions will be containerized with Docker. The entire codebase will be open source and hosted on Gitee.

2. Project Overview

2.1 Objectives
• Provide a visual interface for the pedagogical system
• Display all available levels, chapters, and badges
• Show badge details and list of students who earned each badge
• Create an open source project to encourage student contributions
• Reward contributors with a special badge for accepted pull requests
• Provide a professional, containerized development environment

2.2 Target Audience
All members of the Student Society who wish to participate in the learning program, as well as developers who want to contribute to the platform.

3. Version 1 - Static Platform

3.1 Description

The first version will be a simple, static website with no authentication system. Users can browse all content without logging in. Data will be stored in JSON files and managed by the Student Society administrators.

3.2 Core Features
• Homepage: Overview of the pedagogical system with navigation to levels
• Levels Page: Display all 3 levels with their chapters and requirements
• Badge Catalog: Grid view of all available badges (chapter + master badges)
• Badge Detail Page: Description, requirements, and list of students who earned it
• Leaderboard: Ranking of students by number of badges earned
• Responsive Design: Mobile-friendly interface

3.3 Technical Stack

Component Technology
Frontend HTML5, CSS3, Vanilla JavaScript
Data Storage JSON files (badges.json, students.json, levels.json)
Hosting Gitee Pages (free static hosting)
Containerization Docker with Nginx for local development

4. Version 2 - Vue.js Application

4.1 Description
The second version migrates to Vue.js framework for a more dynamic and maintainable frontend. This version introduces user authentication, allowing students to create accounts, view their personal profiles, and track their own progress.

4.2 Additional Features
• Vue.js SPA: Single Page Application with Vue Router for smooth navigation
• Component Architecture: Reusable Vue components for badges, levels, and profiles
• User Registration & Login: Simple authentication system with local storage
• Personal Profile: User's name, profile picture, current level, and earned badges
• Profile Picture Upload: Allow students to personalize their profile
• Progress Tracking: Visual representation of completed chapters and badges
• State Management: Pinia or Vuex for centralized state management

4.3 Technical Stack

Component Technology
Frontend Vue.js 3 with Vue Router and Pinia
Build Tool Vite for fast development and building
Data Storage JSON files + LocalStorage for user sessions
Containerization Docker with Node.js and Nginx

5. Version 3 - Full-Stack Application

5.1 Description
The third version introduces a proper backend with Python and a relational database. This enables robust data management, secure authentication, and administrative features for managing users and badges.

5.2 Additional Features
• Python Backend: RESTful API with Flask or FastAPI
• Database: PostgreSQL for reliable data persistence
• JWT Authentication: Secure token-based authentication
• Admin Dashboard: Interface for administrators to award badges and manage users
• API Documentation: Swagger/OpenAPI documentation for all endpoints
• Docker Compose: Multi-container setup for frontend, backend, and database

5.3 Technical Stack

Component Technology
Frontend Vue.js 3 (from V2)
Backend Python with Flask or FastAPI
Database PostgreSQL with SQLAlchemy ORM
Authentication JWT tokens with refresh mechanism
Containerization Docker Compose (frontend + backend + PostgreSQL)

5.4 Database Schema
The database will be designed with clear relationships and normalized structure:
Users Table: id (PK), username, email, password_hash, profile_picture, current_level, created_at, updated_at
Levels Table: id (PK), name, description, order, color_code
Chapters Table: id (PK), level_id (FK), name, description, icon, order

Badges Table: id (PK), name, description, icon, type, chapter_id (FK), level_id (FK)
User_Badges Table: id (PK), user_id (FK), badge_id (FK), awarded_at, awarded_by (FK)
User_Chapters Table: id (PK), user_id (FK), chapter_id (FK), status, completed_at

6. Version 4 - Modular Plugin Architecture

6.1 Description
The fourth version transforms the platform into a fully modular system. New features proposed by Student Society members can be easily integrated as independent plugins. The architecture follows the "LEGO
principle" — components can be added or removed without modifying the core codebase.

6.2 Core Concepts
• Plugin System: Each feature is an independent module that can be enabled or disabled
• LEGO Architecture: Add or remove pieces without breaking the whole structure
• Community-Driven: New features proposed and developed by Student Society members
• Configuration-Based: Enable/disable features through simple configuration files
• Standardized API: All plugins follow the same interface for seamless integration

7. Clean Code Standards
   All contributions must follow these clean code principles:
   • Function Length: Maximum 25 lines per function
   • Meaningful Names: Variables and functions must have descriptive, intention-revealing names
   • File Organization: Logical folder structure with separation of concerns
   • Single Responsibility: Each function and module should do one thing well
   • No Duplication: DRY principle - refactor repeated code into reusable functions
   • Consistent Style: ESLint for JavaScript/Vue, Black + Flake8 for Python
   • Self-Documenting Code: Code should be clear enough to minimize comments
   • Docker Best Practices: Multi-stage builds, .dockerignore, minimal base images

8. Open Source & Contributions

8.1 Repository
The project will be hosted on Gitee as a public repository. Any member of the Student Society can view the code, fork the repository, and submit contributions.

8.2 Contribution Process

1. Fork the repository to your personal Gitee account

2. Create a feature branch with a descriptive name
3. Implement your changes following clean code standards
4. Test locally using Docker
5. Submit a Pull Request with a clear description
6. Code review by maintainers
7. Merge upon approval

8.3 Contributor Badge
Special Reward: Any student whose Pull Request is accepted and merged into the main branch will earn the exclusive:
■■ OPEN SOURCE CONTRIBUTOR BADGE ■■
This badge recognizes students who actively contribute to the community platform and demonstrates real-world collaboration skills valued by employers.

8.4 Kanban Board for Task Management
The Student Society will maintain a Kanban board to organize and track development tasks. This allows any member to easily see available tasks and contribute to the project.

Kanban Columns
• To Do: Tasks ready to be picked up by contributors
• In Progress: Tasks currently being worked on
• Blocked: Tasks waiting for dependencies or clarification
• Done: Completed and merged tasks

Task Card Structure
Each task on the Kanban board must include the following information:

Field Description
Title Clear and concise task name
Description Simple explanation of what needs to be done
Expected Outcome What the final result should look like or accomplish
Technologies List of technologies/tools to use (e.g., Vue.js, Python, CSS)

9. Development Timeline

Phase Version Deliverables
Phase 1 V1 Project setup, Docker config, basic HTML structure

Phase 2 V1 Core pages: home, levels, badges, leaderboard
Phase 3 V2 Vue.js migration, component architecture
Phase 4 V2 Authentication, user profiles, progress tracking
Phase 5 V3 Python backend, PostgreSQL, Docker Compose
Phase 6 V3 Admin dashboard, API documentation, testing
Phase 7 V4 Plugin architecture, module system, plugin template
Phase 8 V4 Community plugins development, plugin registry

10. Conclusion
    The Student Society Platform will serve as both a practical tool for our learning community and a
    real-world project where students can gain experience with modern web development, containerization, and collaborative software development.
    By progressing through four versions, contributors will learn HTML/CSS/JS fundamentals (V1), Vue.js
    framework (V2), full-stack development with Python and PostgreSQL (V3), and modular plugin
    architecture (V4). The LEGO-like design ensures the platform can grow and evolve with the community's needs.
    We invite all members to participate in this exciting initiative!

Let's build something great together!

Baptiste Dupuis

Computer Science Instructor
