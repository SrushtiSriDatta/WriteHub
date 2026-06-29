<h1 align="center">WriteHub — Blog Platform</h1>

<p align="center">
  <b>Ideas Worth Writing. Stories Worth Reading.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Node.js-339933?style=for-the-badge&logo=nodedotjs&logoColor=white" />
  <img src="https://img.shields.io/badge/Express.js-000000?style=for-the-badge&logo=express&logoColor=white" />
  <img src="https://img.shields.io/badge/MongoDB-4EA94B?style=for-the-badge&logo=mongodb&logoColor=white" />
  <img src="https://img.shields.io/badge/EJS-B4CA65?style=for-the-badge&logoColor=black" />
  <img src="https://img.shields.io/badge/License-ISC-blue?style=for-the-badge" />
</p>

<p align="center">
  A full-stack blog platform with a public-facing blog and a password-protected admin dashboard — built during a Full Stack Web Development Internship at <b>VrishankSoft Pvt. Ltd.</b>
</p>

---

## About

WriteHub is a production-ready content management system where:
- **Readers** can browse, search, filter, and comment on blog posts
- **Admins** can create, edit, publish, and manage all content from a secure dashboard

---

## Features

### Public (User-Facing)
- Home page with paginated blog posts (6 per page)
- Filter posts by category
- Full-text search across title, excerpt, and tags
- Individual post pages with view count and reading time
- Related posts on each post page
- Comment system (name + message)
- About and Podcast pages
- Contact form that saves messages to the database

### Admin Panel
- Secure login with bcrypt-hashed passwords
- Dashboard with stats — total posts, published, drafts, comments, messages
- Create, edit, and delete blog posts
- Set post status to Draft or Published
- View and delete contact form messages
- Session-based authentication (24-hour expiry)

---

## Tech Stack

| Layer | Technology |
|-------|------------|
| Runtime | Node.js |
| Framework | Express.js v5 |
| Database | MongoDB (via Mongoose) |
| Templating | EJS |
| Auth | express-session + bcryptjs |
| Security | Helmet.js |
| Logging | Morgan |

---

## Getting Started

### Prerequisites
- Node.js v18+
- MongoDB (local or Atlas)

### Installation

```bash
# 1. Clone the repository
git clone https://github.com/SrushtiSriDatta/WriteHub.git
cd WriteHub/Blog\ Platform

# 2. Install dependencies
npm install

# 3. Create .env file
MONGODB_URI=mongodb://localhost:27017/writehub
SESSION_SECRET=your_secret_key_here
PORT=3000

# 4. Seed admin user (run once)
node seed.js

# 5. Start the server
node app.js
