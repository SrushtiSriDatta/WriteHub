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

## Project Structure

```
Blog Platform/
├── app.js                  # Main server, all routes
├── seed.js                 # Seed initial admin user
├── package.json
├── .env                    # Environment variables (not committed)
├── .gitignore
├── models/
│   ├── Admin.js
│   ├── Post.js
│   ├── Comment.js
│   └── Contact.js
├── views/
│   ├── admin/
│   │   ├── login.ejs
│   │   ├── dashboard.ejs
│   │   ├── add.ejs
│   │   ├── edit.ejs
│   │   └── messages.ejs
│   ├── user/
│   │   ├── home.ejs
│   │   ├── post.ejs
│   │   ├── search.ejs
│   │   ├── about.ejs
│   │   ├── contact.ejs
│   │   └── podcast.ejs
│   └── partials/
│       └── navbar.ejs
└── public/
    ├── style.css
    └── images/
```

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
```

Open your browser at `http://localhost:3000`

---

## Routes

### User Routes

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/` | Home page (pagination + filter) |
| GET | `/post/:id` | Single blog post |
| POST | `/comment/:id` | Submit a comment |
| POST | `/search` | Search posts |
| GET | `/about` | About page |
| GET | `/podcast` | Podcast page |
| GET | `/contact` | Contact form |
| POST | `/contact` | Submit contact form |

### Admin Routes

| Method | Route | Description |
|--------|-------|-------------|
| GET | `/admin` | Admin login |
| POST | `/admin` | Login |
| GET | `/dashboard` | Admin dashboard |
| GET | `/add` | New post form |
| POST | `/add` | Create post |
| GET | `/edit/:id` | Edit post form |
| POST | `/edit/:id` | Update post |
| POST | `/delete/:id` | Delete post |
| GET | `/messages` | View messages |
| POST | `/messages/delete/:id` | Delete message |
| GET | `/logout` | Logout |

---

## Post Categories

`Technology` · `Productivity` · `Student Life` · `Books & Learning` · `Project Showcase`

---

## Environment Variables

| Variable | Description |
|----------|-------------|
| `MONGODB_URI` | MongoDB connection string |
| `SESSION_SECRET` | Secret key for session signing |
| `PORT` | Port to run the server (default: 3000) |

---

## Security

- Passwords hashed with **bcryptjs**
- HTTP headers secured with **Helmet.js**
- Admin routes protected by session middleware
- Input trimmed and sanitized before saving to DB
- Regex characters escaped before search queries

---

## Author

**Srushti SriDatta**
- GitHub: [@SrushtiSriDatta](https://github.com/SrushtiSriDatta)
- LinkedIn: [srushti-sri-datta](https://linkedin.com/in/srushti-sri-datta)

> Built during Full Stack Web Development Internship at **VrishankSoft Pvt. Ltd.** (Feb–May 2026)

---

## License

ISC
