# WriteHub — Blog Platform

A full-stack blog platform built with Node.js, Express, MongoDB, and EJS. Supports a public-facing blog with categories, comments, and search, plus a password-protected admin dashboard for managing posts and messages.

---

## Tech Stack

| Layer       | Technology                        |
|-------------|-----------------------------------|
| Runtime     | Node.js                           |
| Framework   | Express.js v5                     |
| Database    | MongoDB (via Mongoose)            |
| Templating  | EJS                               |
| Auth        | express-session + bcryptjs        |
| Security    | Helmet.js                         |
| Logging     | Morgan                            |

---

## Features

### Public (User-Facing)
- Home page with paginated blog posts (6 per page)
- Filter posts by category
- Full-text search across title, excerpt, and tags
- Individual post pages with view count and estimated reading time
- Related posts section on each post page
- Comment system (name + message)
- About and Podcast pages
- Contact form that saves messages to the database

### Admin Panel
- Secure login with bcrypt-hashed passwords
- Dashboard with stats: total posts, published, drafts, comments, messages
- Create, edit, and delete blog posts
- Set post status to Draft or Published
- View and delete contact form messages
- Session-based authentication (24-hour expiry)

---

## Project Structure

```
Blog Platform/
├── app.js                  # Main server file, all routes
├── seed.js                 # Script to seed initial admin user
├── package.json
├── .env                    # Environment variables (not committed)
├── .gitignore
├── models/
│   ├── Admin.js            # Admin user schema
│   ├── Post.js             # Blog post schema
│   ├── Comment.js          # Comment schema
│   └── Contact.js          # Contact form schema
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

1. Clone the repository:
   ```bash
   git clone https://github.com/SrushtiSriDatta/WriteHub.git
   cd WriteHub/Blog\ Platform
   ```

2. Install dependencies:
   ```bash
   npm install
   ```

3. Create a `.env` file in the `Blog Platform/` folder:
   ```
   MONGODB_URI=mongodb://localhost:27017/writehub
   SESSION_SECRET=your_secret_key_here
   PORT=3000
   ```

4. Seed the admin user (run once):
   ```bash
   node seed.js
   ```

5. Start the server:
   ```bash
   node app.js
   ```

6. Open your browser at `http://localhost:3000`

---

## Routes

### User Routes

| Method | Route           | Description                        |
|--------|-----------------|------------------------------------|
| GET    | `/`             | Home page (with pagination/filter) |
| GET    | `/post/:id`     | Single blog post                   |
| POST   | `/comment/:id`  | Submit a comment                   |
| POST   | `/search`       | Search posts                       |
| GET    | `/about`        | About page                         |
| GET    | `/podcast`      | Podcast page                       |
| GET    | `/contact`      | Contact form                       |
| POST   | `/contact`      | Submit contact form                |

### Admin Routes

| Method | Route                  | Description              |
|--------|------------------------|--------------------------|
| GET    | `/admin`               | Admin login page         |
| POST   | `/admin`               | Login                    |
| GET    | `/dashboard`           | Admin dashboard          |
| GET    | `/add`                 | New post form            |
| POST   | `/add`                 | Create post              |
| GET    | `/edit/:id`            | Edit post form           |
| POST   | `/edit/:id`            | Update post              |
| POST   | `/delete/:id`          | Delete post              |
| GET    | `/messages`            | View contact messages    |
| POST   | `/messages/delete/:id` | Delete a message         |
| GET    | `/logout`              | Logout                   |

---

## Post Categories

- Technology
- Productivity
- Student Life
- Books & Learning
- Project Showcase

---

## Environment Variables

| Variable       | Description                        |
|----------------|------------------------------------|
| `MONGODB_URI`  | MongoDB connection string          |
| `SESSION_SECRET` | Secret key for session signing   |
| `PORT`         | Port to run the server (default: 3000) |

---

## Security

- Passwords hashed with **bcryptjs**
- HTTP headers secured with **Helmet.js**
- Admin routes protected by session middleware
- Input trimmed and sanitized before saving to DB
- Regex special characters escaped before search queries

---

## License

ISC
