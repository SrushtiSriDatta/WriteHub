# MindScribe — Complete Upgrade Guide
## From Basic Blog to Major Project (One-Day Sprint)

**Project:** Blog Writer / Blog Platform  
**Company:** Vrishanksoft (OPC) Pvt. Ltd.  
**College:** GSSSIETW, Mysuru — Dept of ECE  
**Tech Stack:** Node.js · Express.js · MongoDB (Local Compass) · EJS · HTML · CSS · JavaScript  

---

## What We Are Adding

| Feature | Why It Matters |
|---------|---------------|
| `.env` + `dotenv` | No hardcoded secrets — professional config management |
| `bcryptjs` | Hashed admin password — secure login |
| `helmet` + `morgan` | Security headers + request logging |
| Updated Post model | Adds category, tags, excerpt, status, readingTime, views, timestamps |
| Comment model | Users can comment on posts — shows DB relationships |
| Admin model | Admin stored in DB with hashed password (not hardcoded) |
| `seed.js` | Pre-loads 10 real blog posts + creates admin user |
| New `app.js` | Error handling, category filter, pagination, comment routes |
| New `style.css` | Green/orange design system — modern, responsive |
| New EJS views | All pages redesigned — clean, impressive, professional |

---

## BEFORE YOU START

1. Open **MongoDB Compass** — make sure it is connected to `localhost:27017`
2. Open your project folder in VS Code
3. Open terminal in VS Code (`Ctrl + backtick`)
4. You should be inside the `Blog Platform` folder (where `app.js` is)

---

## STEP 1 — Install New Packages

**Concept:** npm packages are tools you add to your project. `dotenv` reads secret values from a `.env` file. `bcryptjs` hashes passwords so they can't be read if the database is exposed. `helmet` adds security headers. `morgan` logs every request to the console.

**Run in terminal:**
```
npm install dotenv bcryptjs helmet morgan
```

**Verify:** Open `package.json` — you should see all four under `dependencies`.

---

## STEP 2 — Create .env File

**Concept:** A `.env` file stores secrets outside your code. You never push this file to GitHub. This is standard professional practice. `dotenv` reads this file and makes values available via `process.env.VARIABLE_NAME`.

**Action:** Create a new file named `.env` (exactly this — no other extension) in your project root (same folder as `app.js`).

**File: `.env`**
```
PORT=3000
MONGODB_URI=mongodb://127.0.0.1:27017/mindscribe
SESSION_SECRET=mindscribe_super_secret_key_2024
```

> Note: Database name changes from `blogDB` to `mindscribe` to match the new brand.

---

## STEP 3 — Replace models/Post.js

**Concept:** Mongoose schemas define the shape of your data in MongoDB. Adding fields like `category`, `excerpt`, `status`, `readingTime`, and `views` to the schema means every post document in MongoDB will carry this extra information. `timestamps: true` tells Mongoose to automatically add `createdAt` and `updatedAt` to every document.

**File: `models/Post.js`**  
**Action: Replace the entire file with this code**

```javascript
const mongoose = require('mongoose');

const postSchema = new mongoose.Schema({
  title:       { type: String, required: true, trim: true },
  content:     { type: String, required: true },
  excerpt:     { type: String, trim: true },
  category: {
    type: String,
    enum: ['Technology', 'Productivity', 'Student Life', 'Books & Learning', 'Project Showcase'],
    default: 'Technology'
  },
  tags:        { type: [String], default: [] },
  status:      { type: String, enum: ['draft', 'published'], default: 'published' },
  readingTime: { type: Number, default: 1 },
  views:       { type: Number, default: 0 },
  author:      { type: String, default: 'MindScribe Team' }
}, { timestamps: true });

module.exports = mongoose.model('Post', postSchema);
```

---

## STEP 4 — Create models/Comment.js

**Concept:** This is a new MongoDB model for comments. `postId` stores a reference to which Post the comment belongs to — this is called a database relationship. One Post can have many Comments. `mongoose.Schema.Types.ObjectId` is MongoDB's way of storing a reference to another document.

**File: `models/Comment.js`**  
**Action: Create this as a new file inside the `models/` folder**

```javascript
const mongoose = require('mongoose');

const commentSchema = new mongoose.Schema({
  postId:  { type: mongoose.Schema.Types.ObjectId, ref: 'Post', required: true },
  name:    { type: String, required: true, trim: true },
  content: { type: String, required: true, trim: true }
}, { timestamps: true });

module.exports = mongoose.model('Comment', commentSchema);
```

---

## STEP 5 — Create models/Admin.js

**Concept:** Instead of hardcoding `admin/1234` in `app.js`, the admin user is now stored in MongoDB with a hashed password. The `seed.js` script (next step) will create this record. At login, we use `bcrypt.compare()` to check if the entered password matches the hash.

**File: `models/Admin.js`**  
**Action: Create this as a new file inside the `models/` folder**

```javascript
const mongoose = require('mongoose');

const adminSchema = new mongoose.Schema({
  username: { type: String, required: true, unique: true },
  password: { type: String, required: true }
});

module.exports = mongoose.model('Admin', adminSchema);
```

---

## STEP 6 — Create seed.js

**Concept:** A seed script is a one-time script that populates your database with initial data. It clears existing data, creates the admin user with a hashed password, and inserts 10 real blog posts. You run it once with `node seed.js`, then never again (unless you want to reset).

**bcrypt hash explained:** `bcrypt.hash('admin123', 10)` takes the plain text password `admin123` and runs it through the bcrypt algorithm 2^10 = 1024 times, producing a unique hash string. The `10` is called the "salt rounds" — more rounds = stronger but slower.

**File: `seed.js`**  
**Action: Create this as a new file in the project root (same folder as app.js)**

```javascript
require('dotenv').config();
const mongoose = require('mongoose');
const bcrypt = require('bcryptjs');
const Post = require('./models/Post');
const Admin = require('./models/Admin');

mongoose.connect(process.env.MONGODB_URI)
  .then(() => console.log('Connected to MongoDB for seeding...'))
  .catch(err => { console.error(err); process.exit(1); });

const posts = [
  {
    title: 'How I Built My First Full-Stack Web App in 30 Days',
    category: 'Technology',
    excerpt: 'A personal journey of learning Node.js, Express, and MongoDB while building a complete web application from scratch.',
    content: `Building a full-stack web application for the first time feels overwhelming. You are dealing with servers, databases, APIs, and frontend design all at once. But breaking it into small daily goals makes it completely manageable.

In the first week, focus entirely on the backend. Set up Node.js, learn Express routes, and connect to MongoDB. The key insight is that Express is just a thin layer over Node's HTTP module that makes routing much cleaner and more organized.

By week two, basic CRUD operations should be working. Week three is about the frontend — using EJS templates to render dynamic data from the database. The final week is for polish: better styling, error handling, and testing edge cases.

The biggest lesson is this: do not wait until you know everything before building. Build first, learn as problems arise. Your first full-stack app does not need to be perfect. It just needs to work. Perfection is an enemy of progress, especially when you are learning.`,
    tags: ['nodejs', 'expressjs', 'mongodb', 'beginners', 'webdev'],
    readingTime: 6,
    author: 'MindScribe Team',
    status: 'published'
  },
  {
    title: 'The Pomodoro Technique: Does It Actually Work?',
    category: 'Productivity',
    excerpt: 'An honest review of the popular time management method after using it for three months during exam season.',
    content: `The Pomodoro Technique is deceptively simple: work for 25 minutes, take a 5-minute break, then repeat. After four cycles, take a longer break of 15 to 30 minutes. I tried it for three months during exam season, and the results genuinely surprised me.

What actually worked well: the forced breaks prevented the mental fatigue I used to feel after hours of continuous studying. Knowing I only had to focus for 25 minutes made it much easier to start on boring or difficult subjects. The psychological trick of a timer creates a sense of urgency that regular studying lacks.

What did not work: creative tasks and deep coding sessions were constantly interrupted. Some problems need more than 25 minutes of uninterrupted focus to properly understand and solve. Breaking that flow actually hurt my progress on complex programming assignments.

My honest verdict: use Pomodoro for memorization-heavy tasks, reading, and revision. Skip it for complex problem-solving or creative work. It is a tool, not a universal solution. The best productivity system is the one you actually stick to consistently.`,
    tags: ['productivity', 'studytips', 'timemanagement'],
    readingTime: 4,
    author: 'MindScribe Team',
    status: 'published'
  },
  {
    title: '5 VS Code Extensions Every Developer Needs in 2025',
    category: 'Technology',
    excerpt: 'These five extensions will make your development workflow significantly faster and more enjoyable.',
    content: `After using VS Code for over two years and trying dozens of extensions, these five have made the biggest difference in my daily workflow. Every developer from beginner to senior will benefit from each of these.

Prettier - Code Formatter automatically formats your code every time you save. No more manually fixing indentation or arguing about code style. Set it once and forget it. Your code will always look consistent and professional.

GitLens supercharges VS Code's built-in Git capabilities. It shows you exactly who changed what, when, and why — inline as you read the code. Incredibly useful for understanding codebases and debugging issues quickly.

Thunder Client is a lightweight REST API client built directly into VS Code. No need to switch to Postman or any external tool. Test your APIs right next to your code. It saves more time than you would expect.

Error Lens displays error and warning messages inline next to the actual code line, instead of making you hover over red squiggles. You see problems the moment they happen, which dramatically speeds up debugging sessions.

Path Intellisense autocompletes file paths as you type them. Sounds small, but when you work with projects that have dozens of nested folders, this saves significant time and prevents frustrating typos in import statements.`,
    tags: ['vscode', 'tools', 'developer', 'productivity'],
    readingTime: 5,
    author: 'MindScribe Team',
    status: 'published'
  },
  {
    title: 'What Nobody Tells You About Final Year Engineering',
    category: 'Student Life',
    excerpt: 'The honest truths about the final year of engineering that seniors never share with juniors.',
    content: `Final year engineering sounds exciting from the outside. Projects, internships, placements, freedom. But there are things seniors rarely warn you about, and knowing them early can save you a lot of stress and wasted time.

The placement process starts much earlier than you think. Most companies visit campuses in the first semester of final year. If you wait until the second semester to prepare, you have already missed the best opportunities. Start building your skills, resume, and GitHub profile in third year itself.

Your project matters more than your GPA to most tech companies. A working, deployed project with clean code tells an interviewer more about your abilities than a 9 CGPA with no practical work. Pick a project you can genuinely explain and defend in an interview.

Internships change everything. Even a one-month internship at a small company teaches you more about real-world software development than two full semesters of college. The gap between classroom learning and industry practice is enormous, and an internship bridges that gap faster than anything else.

Manage your energy, not just your time. Final year has simultaneous demands: attendance, projects, internship applications, interviews, and exams. You cannot do everything at full effort. Decide what matters most and invest your energy there deliberately.`,
    tags: ['engineering', 'studentlife', 'placement', 'finalyear'],
    readingTime: 7,
    author: 'MindScribe Team',
    status: 'published'
  },
  {
    title: 'Atomic Habits — The One Book That Changed How I Study',
    category: 'Books & Learning',
    excerpt: 'Key takeaways from James Clear\'s bestselling book and how I applied them to completely transform my study routine.',
    content: `Atomic Habits by James Clear is one of those rare books that changes how you think about personal improvement entirely. The core idea is elegantly simple: focus on small improvements rather than dramatic goals, and build systems rather than chase outcomes.

The most powerful insight for students is the 1 percent rule. If you get 1 percent better at something every day, after one year you will be 37 times better. Conversely, getting 1 percent worse every day means nearly reaching zero. Small habits compound dramatically over time, in both directions.

Clear introduces the concept of identity-based habits. Instead of saying I want to read more books, say I am someone who reads every day. When your habits align with your identity, they become self-reinforcing. I started calling myself a developer before I finished my first project, and it changed how seriously I took my daily practice.

The habit loop — cue, craving, response, reward — explains why habits stick or fail. To build a new study habit, make it obvious by keeping your books on your desk, attractive by pairing it with something enjoyable, easy by starting with just 20 minutes, and satisfying by tracking your streak. All four elements working together make the habit almost automatic within three weeks.

If you read only one book this year, make it Atomic Habits. The principles apply to fitness, coding, studying, relationships — any area where you want consistent long-term improvement.`,
    tags: ['books', 'habits', 'learning', 'selfimprovement'],
    readingTime: 5,
    author: 'MindScribe Team',
    status: 'published'
  },
  {
    title: 'Building a REST API with Node.js and Express — A Beginner\'s Guide',
    category: 'Technology',
    excerpt: 'Step-by-step guide to building your first REST API from scratch using Node.js and Express.',
    content: `A REST API is the backbone of modern web applications. It is how your frontend communicates with your backend, and how different services talk to each other. Building one from scratch with Node.js and Express is simpler than it sounds.

Start by setting up a basic Express server. Install express and run npm init, then create your main file. Three lines of code are enough to have a working server: require express, create the app object, and call app.listen with your chosen port number.

Routes are the core of any REST API. Each route handles a specific URL and HTTP method combination. GET /users returns all users. POST /users creates a new one. PUT /users/:id updates a specific one. DELETE /users/:id removes it. This CRUD pattern maps directly to database operations and is the foundation of every API.

Connect MongoDB using Mongoose to give your API persistent data storage. Define a schema that describes the shape of your data, then use the model to interact with the database. Mongoose methods like find, create, findByIdAndUpdate, and findByIdAndDelete handle all common operations cleanly and consistently.

Always add proper error handling to your routes. Wrap database operations in try-catch blocks and return appropriate HTTP status codes. 200 for success, 201 for created, 400 for bad requests, 404 for not found, and 500 for server errors. These codes tell the client exactly what happened without needing to read any error message.`,
    tags: ['nodejs', 'api', 'expressjs', 'tutorial', 'mongodb'],
    readingTime: 8,
    author: 'MindScribe Team',
    status: 'published'
  },
  {
    title: 'How to Land Your First Internship With Zero Experience',
    category: 'Student Life',
    excerpt: 'A practical, honest guide to getting your first tech internship even when you have no prior work experience.',
    content: `The most frustrating catch-22 in any career is needing experience to get experience. Every internship posting seems to want candidates who already have internship experience. Here is how to break that cycle practically.

Your GitHub profile is your portfolio. Create projects and push them publicly. They do not need to be complex — a to-do app, a weather app, or a simple blog platform are perfectly respectable starting projects. What matters is that you built it yourself, it works, and the code is readable. Recruiters look at GitHub before resumes.

Apply to smaller companies. Everyone applies to big names and gets rejected. Local startups, small agencies, and companies with fewer than 50 employees are far more likely to take a chance on a motivated student with no experience. A smaller company also gives you more hands-on responsibility from day one.

Write a specific cover letter for each application. One sentence explaining why you are interested in that particular company goes further than a generic template. Hiring managers read hundreds of applications. Standing out requires demonstrating that you actually know what the company does and why you want to be there.

Show your learning process. A GitHub commit history showing consistent practice, a blog about what you are learning, or a portfolio of small projects all demonstrate initiative. Companies hire attitude and potential as much as they hire existing skills. Show them you are someone who builds things even when nobody is asking you to.`,
    tags: ['internship', 'career', 'studentlife', 'jobs'],
    readingTime: 6,
    author: 'MindScribe Team',
    status: 'published'
  },
  {
    title: 'My Notion Setup for Managing College Projects',
    category: 'Productivity',
    excerpt: 'How I use Notion to track assignments, projects, and deadlines without ever missing something important.',
    content: `I used to manage college deadlines with a mix of WhatsApp forwards, sticky notes, and memory. I missed two assignment submissions in third year before finally building a system in Notion that actually works consistently.

The core of my setup is a single Master Tasks database. Every assignment, project, lab record, and exam gets an entry here with a title, course name, due date, status, and priority level. A filtered view called This Week shows only items due in the next seven days. I check it every morning. This single habit eliminated missed deadlines completely.

For each major project, I create a separate page linked to the task entry. Inside that page I keep the problem statement, my approach notes, resources I find useful, and a simple progress checklist. Having everything in one place means I never waste time hunting for information I already found once.

The weekly review is the most important part of the entire system. Every Sunday I spend 20 minutes reviewing the week ahead, archiving completed tasks, and adding new ones. It takes less time than a single class but gives me a clear picture of everything that is coming.

Notion is free for students and works across all devices. But the tool matters far less than the habit of consistently updating it. Start with just the task database. Do not build the perfect system on day one. Build something simple that you will actually use every day.`,
    tags: ['notion', 'productivity', 'organization', 'college'],
    readingTime: 4,
    author: 'MindScribe Team',
    status: 'published'
  },
  {
    title: 'Understanding Git for the First Time — No Jargon',
    category: 'Technology',
    excerpt: 'Git explained in plain language for students who keep putting off learning it.',
    content: `Git is the one tool that every developer uses every single day, yet most programming courses barely cover it. If you have been avoiding Git because the terminology feels confusing, this explanation is written specifically for you.

Git is a tool that takes snapshots of your project at different points in time. Each snapshot is called a commit. If you break something, you can go back to any previous snapshot. If you want to try a new feature without risking your working code, you create a branch — a separate line of development that does not affect the main codebase until you are ready to merge it.

The three most important commands are git add, git commit, and git push. Git add selects the files you want to include in your next snapshot. Git commit creates the snapshot with a message describing what changed. Git push sends your commits to GitHub so they are stored online and accessible from any computer, anywhere.

GitHub is not the same as Git. Git is the tool that runs on your computer and tracks changes locally. GitHub is a website that stores your Git repositories online and makes them shareable. Think of Git as Microsoft Word and GitHub as Google Drive. One is the application, the other is the cloud storage service.

Start with four commands: git init to set up a new repository, git add . to stage all changes, git commit -m with a message to save a snapshot, and git push to upload to GitHub. You can learn everything else as you need it. Git has many features but these four cover most of your daily work.`,
    tags: ['git', 'github', 'versioncontrol', 'beginners'],
    readingTime: 5,
    author: 'MindScribe Team',
    status: 'published'
  },
  {
    title: 'Why Every Engineering Student Should Start a Blog',
    category: 'Student Life',
    excerpt: 'Starting a blog during your engineering years is one of the best career decisions you can make.',
    content: `When I tell engineering students they should start a blog, the most common response is that they do not know enough to write about anything. That response is exactly wrong, and it is exactly why you should start writing now.

Writing forces you to understand things properly. You can have a vague understanding of a concept in your head that feels like real knowledge. The moment you try to explain it clearly in writing, every gap in your understanding becomes immediately obvious. Writing is the most powerful learning tool available to students, and it is completely free.

A blog builds your professional presence years before you graduate. Recruiters and hiring managers search for candidates online. A blog that documents your learning journey — even beginner-level content — tells a powerful story about initiative and consistency. Most candidates have only a resume. You will have proof of your thinking and your growth over time.

Your early posts do not need to be expert-level content. Document what you are learning this week. Explain a concept that confused you and how you finally understood it. Describe a project you built and what went wrong. Write the explanation you wish you had found when you were struggling. That kind of content is genuinely valuable because every beginner goes through exactly the same confusion.

Start small. One post per month is enough to build a meaningful archive over two years. Do not wait for permission, expertise, or a perfect platform. The habit of writing and publishing regularly will compound into something genuinely impressive by the time you graduate and start interviewing.`,
    tags: ['blogging', 'engineering', 'career', 'writing'],
    readingTime: 4,
    author: 'MindScribe Team',
    status: 'published'
  }
];

async function seed() {
  try {
    await Post.deleteMany({});
    await Admin.deleteMany({});
    console.log('Cleared existing data');

    await Post.insertMany(posts);
    console.log('10 blog posts seeded successfully');

    const hashedPassword = await bcrypt.hash('admin123', 10);
    await Admin.create({ username: 'admin', password: hashedPassword });
    console.log('Admin user created — username: admin  password: admin123');

    console.log('\nSeeding complete! Now run: node app.js');
    mongoose.connection.close();
  } catch (err) {
    console.error('Seeding error:', err);
    mongoose.connection.close();
  }
}

seed();
```

---

## STEP 7 — Replace app.js (Complete Rewrite)

**Concept — What changed and why:**
- `require('dotenv').config()` must be the very first line so all `process.env` values load before anything else
- `helmet` adds security headers in one line
- `morgan('dev')` logs every request in color: `GET / 200 12ms`
- Admin login now queries MongoDB and uses `bcrypt.compare()` to check the hashed password
- Every route has `try-catch` — if the database fails, the server returns an error message instead of crashing
- Home page accepts `?category=` and `?page=` query parameters for filtering and pagination
- `$inc: { views: 1 }` increments the view counter atomically every time a post is opened
- Delete is now a `POST` request (more secure — GET requests should not have side effects)

**File: `app.js`**  
**Action: Replace the entire file with this code**

```javascript
require('dotenv').config();
const express    = require('express');
const mongoose   = require('mongoose');
const session    = require('express-session');
const bodyParser = require('body-parser');
const path       = require('path');
const helmet     = require('helmet');
const morgan     = require('morgan');
const bcrypt     = require('bcryptjs');

const Post    = require('./models/Post');
const Comment = require('./models/Comment');
const Admin   = require('./models/Admin');

const app = express();

mongoose.connect(process.env.MONGODB_URI)
  .then(() => console.log('Connected to MongoDB'))
  .catch(err => console.error('MongoDB Error:', err));

app.use(helmet({ contentSecurityPolicy: false }));
app.use(morgan('dev'));
app.use(express.static(path.join(__dirname, 'public')));
app.use(bodyParser.urlencoded({ extended: true }));
app.use(session({
  secret: process.env.SESSION_SECRET,
  resave: false,
  saveUninitialized: false,
  cookie: { maxAge: 24 * 60 * 60 * 1000 }
}));

app.set('view engine', 'ejs');
app.set('views', path.join(__dirname, 'views'));

function isAdmin(req, res, next) {
  if (req.session.admin) return next();
  res.redirect('/admin');
}

function calcReadingTime(text) {
  const words = text.trim().split(/\s+/).length;
  return Math.max(1, Math.ceil(words / 200));
}

// ── USER ROUTES ──────────────────────────────────────────────────────────────

app.get('/', async (req, res) => {
  try {
    const { category, page = 1 } = req.query;
    const limit = 6;
    const skip  = (page - 1) * limit;
    const filter = { status: 'published' };
    if (category) filter.category = category;

    const posts      = await Post.find(filter).sort({ createdAt: -1 }).skip(skip).limit(limit);
    const total      = await Post.countDocuments(filter);
    const totalPages = Math.ceil(total / limit);
    const categories = ['Technology', 'Productivity', 'Student Life', 'Books & Learning', 'Project Showcase'];

    res.render('user/home', {
      posts, categories,
      selectedCategory: category || '',
      currentPage: parseInt(page),
      totalPages
    });
  } catch (err) {
    res.status(500).send('Server Error');
  }
});

app.get('/post/:id', async (req, res) => {
  try {
    const post = await Post.findByIdAndUpdate(
      req.params.id,
      { $inc: { views: 1 } },
      { new: true }
    );
    if (!post) return res.status(404).send('Post not found');

    const comments     = await Comment.find({ postId: req.params.id }).sort({ createdAt: -1 });
    const relatedPosts = await Post.find({
      category: post.category,
      _id:      { $ne: post._id },
      status:   'published'
    }).limit(3);

    res.render('user/post', { post, comments, relatedPosts });
  } catch (err) {
    res.status(500).send('Server Error');
  }
});

app.post('/comment/:postId', async (req, res) => {
  try {
    const { name, content } = req.body;
    if (name && content) {
      await Comment.create({
        postId:  req.params.postId,
        name:    name.trim(),
        content: content.trim()
      });
    }
    res.redirect('/post/' + req.params.postId);
  } catch (err) {
    res.redirect('/post/' + req.params.postId);
  }
});

app.post('/search', async (req, res) => {
  try {
    const query = req.body.query ? req.body.query.trim() : '';
    if (!query) return res.redirect('/');

    const escaped = query.replace(/[.*+?^${}()|[\]\\]/g, '\\$&');
    const posts = await Post.find({
      status: 'published',
      $or: [
        { title:   { $regex: escaped, $options: 'i' } },
        { excerpt: { $regex: escaped, $options: 'i' } },
        { tags:    { $in: [new RegExp(escaped, 'i')] } }
      ]
    });
    res.render('user/search', { posts, query });
  } catch (err) {
    res.status(500).send('Server Error');
  }
});

app.get('/about',   (req, res) => res.render('user/about'));
app.get('/contact', (req, res) => res.render('user/contact'));
app.get('/podcast', (req, res) => res.render('user/podcast'));

// ── ADMIN ROUTES ─────────────────────────────────────────────────────────────

app.get('/admin', (req, res) => {
  if (req.session.admin) return res.redirect('/dashboard');
  res.render('admin/login', { error: null });
});

app.post('/admin', async (req, res) => {
  try {
    const { username, password } = req.body;
    const admin = await Admin.findOne({ username });
    if (!admin || !(await bcrypt.compare(password, admin.password))) {
      return res.render('admin/login', { error: 'Invalid username or password' });
    }
    req.session.admin = username;
    res.redirect('/dashboard');
  } catch (err) {
    res.render('admin/login', { error: 'Something went wrong. Try again.' });
  }
});

app.get('/dashboard', isAdmin, async (req, res) => {
  try {
    const posts         = await Post.find().sort({ createdAt: -1 });
    const totalComments = await Comment.countDocuments();
    res.render('admin/dashboard', {
      posts,
      totalPosts:      posts.length,
      publishedPosts:  posts.filter(p => p.status === 'published').length,
      draftPosts:      posts.filter(p => p.status === 'draft').length,
      totalComments
    });
  } catch (err) {
    res.status(500).send('Server Error');
  }
});

app.get('/add', isAdmin, (req, res) => {
  const categories = ['Technology', 'Productivity', 'Student Life', 'Books & Learning', 'Project Showcase'];
  res.render('admin/add', { categories });
});

app.post('/add', isAdmin, async (req, res) => {
  try {
    const { title, content, excerpt, category, tags, status } = req.body;
    const tagsArray = tags ? tags.split(',').map(t => t.trim()).filter(Boolean) : [];
    await Post.create({
      title:       title.trim(),
      content:     content.trim(),
      excerpt:     excerpt ? excerpt.trim() : content.trim().substring(0, 150) + '...',
      category,
      tags:        tagsArray,
      status:      status || 'published',
      readingTime: calcReadingTime(content),
      author:      'MindScribe Team'
    });
    res.redirect('/dashboard');
  } catch (err) {
    res.status(500).send('Error creating post');
  }
});

app.get('/edit/:id', isAdmin, async (req, res) => {
  try {
    const post = await Post.findById(req.params.id);
    if (!post) return res.status(404).send('Post not found');
    const categories = ['Technology', 'Productivity', 'Student Life', 'Books & Learning', 'Project Showcase'];
    res.render('admin/edit', { post, categories });
  } catch (err) {
    res.status(500).send('Server Error');
  }
});

app.post('/edit/:id', isAdmin, async (req, res) => {
  try {
    const { title, content, excerpt, category, tags, status } = req.body;
    const tagsArray = tags ? tags.split(',').map(t => t.trim()).filter(Boolean) : [];
    await Post.findByIdAndUpdate(req.params.id, {
      title:       title.trim(),
      content:     content.trim(),
      excerpt:     excerpt ? excerpt.trim() : content.trim().substring(0, 150) + '...',
      category,
      tags:        tagsArray,
      status,
      readingTime: calcReadingTime(content)
    });
    res.redirect('/dashboard');
  } catch (err) {
    res.status(500).send('Error updating post');
  }
});

app.post('/delete/:id', isAdmin, async (req, res) => {
  try {
    await Post.findByIdAndDelete(req.params.id);
    await Comment.deleteMany({ postId: req.params.id });
    res.redirect('/dashboard');
  } catch (err) {
    res.status(500).send('Server Error');
  }
});

app.get('/logout', (req, res) => {
  req.session.destroy(() => res.redirect('/admin'));
});

app.use((req, res) => res.status(404).send('<h1 style="font-family:sans-serif;text-align:center;margin-top:100px">404 — Page Not Found</h1><p style="text-align:center"><a href="/">Go Home</a></p>'));

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => console.log(`MindScribe running at http://localhost:${PORT}`));
```

---

## STEP 8 — Replace public/style.css

**Concept:** CSS variables (declared inside `:root {}`) let you define colors once and reuse them everywhere. If you want to change the primary color, you change it in one place and every element using `var(--primary)` updates automatically. The `@media` query at the bottom makes the layout responsive — on screens narrower than 768px (mobile), the grid changes to a single column.

**File: `public/style.css`**  
**Action: Replace the entire file with this code**

```css
/* ── VARIABLES ───────────────────────────────────────────────────────────── */
:root {
  --primary:       #2D6A4F;
  --primary-light: #52B788;
  --primary-dark:  #1B4332;
  --accent:        #F4A261;
  --accent-dark:   #E76F51;
  --bg:            #F8F9FA;
  --bg-dark:       #ECEFF1;
  --white:         #FFFFFF;
  --text:          #1A1A2E;
  --text-muted:    #6C757D;
  --border:        #DEE2E6;
  --shadow:        0 2px 15px rgba(0,0,0,0.08);
  --shadow-hover:  0 8px 25px rgba(0,0,0,0.14);
  --radius:        12px;
  --radius-sm:     8px;
}

/* ── RESET ───────────────────────────────────────────────────────────────── */
* { margin: 0; padding: 0; box-sizing: border-box; }
body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, Oxygen, Ubuntu, sans-serif;
  background: var(--bg);
  color: var(--text);
  line-height: 1.6;
}
a { text-decoration: none; color: inherit; }

/* ── NAVBAR ──────────────────────────────────────────────────────────────── */
.navbar {
  background: var(--white);
  border-bottom: 1px solid var(--border);
  position: sticky;
  top: 0;
  z-index: 100;
  box-shadow: 0 2px 10px rgba(0,0,0,0.05);
}
.navbar-inner {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 24px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  height: 64px;
}
.navbar-brand { font-size: 1.5rem; font-weight: 700; color: var(--primary); letter-spacing: -0.5px; }
.navbar-brand span { color: var(--accent); }
.navbar-links { display: flex; gap: 4px; list-style: none; }
.navbar-links a {
  padding: 8px 14px;
  border-radius: var(--radius-sm);
  color: var(--text-muted);
  font-weight: 500;
  font-size: 0.9rem;
  transition: all 0.2s;
}
.navbar-links a:hover { color: var(--primary); background: rgba(45,106,79,0.08); }
.navbar-search { display: flex; gap: 8px; }
.navbar-search input {
  padding: 8px 14px;
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  font-size: 0.88rem;
  outline: none;
  transition: border-color 0.2s;
  width: 190px;
  font-family: inherit;
}
.navbar-search input:focus { border-color: var(--primary); }
.btn-search {
  padding: 8px 16px;
  background: var(--primary);
  color: white;
  border: none;
  border-radius: var(--radius-sm);
  cursor: pointer;
  font-size: 0.88rem;
  font-family: inherit;
  transition: background 0.2s;
}
.btn-search:hover { background: var(--primary-dark); }

/* ── HERO ────────────────────────────────────────────────────────────────── */
.hero {
  background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%);
  color: white;
  padding: 64px 24px;
  text-align: center;
}
.hero h1 { font-size: 2.6rem; font-weight: 800; margin-bottom: 12px; letter-spacing: -1px; }
.hero h1 span { color: var(--accent); }
.hero p { font-size: 1.1rem; opacity: 0.85; }

/* ── CONTAINER ───────────────────────────────────────────────────────────── */
.container { max-width: 1200px; margin: 0 auto; padding: 0 24px; }

/* ── CATEGORIES ──────────────────────────────────────────────────────────── */
.categories { padding: 28px 0 12px; }
.categories-inner {
  max-width: 1200px;
  margin: 0 auto;
  padding: 0 24px;
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}
.cat-btn {
  padding: 7px 18px;
  border: 2px solid var(--border);
  background: white;
  border-radius: 20px;
  font-size: 0.83rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s;
  color: var(--text-muted);
  text-decoration: none;
  display: inline-block;
  font-family: inherit;
}
.cat-btn:hover, .cat-btn.active {
  border-color: var(--primary);
  background: var(--primary);
  color: white;
}

/* ── POSTS SECTION ───────────────────────────────────────────────────────── */
.posts-section { padding: 28px 0 48px; }
.section-title { font-size: 1.3rem; font-weight: 700; margin-bottom: 24px; }

/* ── POST CARDS ──────────────────────────────────────────────────────────── */
.posts-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }
.post-card {
  background: white;
  border-radius: var(--radius);
  overflow: hidden;
  box-shadow: var(--shadow);
  transition: all 0.3s;
  display: flex;
  flex-direction: column;
}
.post-card:hover { transform: translateY(-5px); box-shadow: var(--shadow-hover); }
.post-card-img {
  height: 150px;
  background: linear-gradient(135deg, var(--primary) 0%, var(--primary-light) 100%);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 2.8rem;
}
.post-card-body { padding: 20px; flex: 1; display: flex; flex-direction: column; }
.post-card-category {
  display: inline-block;
  background: rgba(45,106,79,0.1);
  color: var(--primary);
  padding: 3px 10px;
  border-radius: 20px;
  font-size: 0.73rem;
  font-weight: 700;
  margin-bottom: 10px;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}
.post-card h3 { font-size: 1rem; font-weight: 700; margin-bottom: 10px; line-height: 1.4; }
.post-card h3 a:hover { color: var(--primary); }
.post-card p { color: var(--text-muted); font-size: 0.87rem; line-height: 1.6; flex: 1; margin-bottom: 16px; }
.post-card-meta {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 0.77rem;
  color: var(--text-muted);
  border-top: 1px solid var(--border);
  padding-top: 12px;
}
.read-time { color: var(--accent-dark); font-weight: 600; }

/* ── PAGINATION ──────────────────────────────────────────────────────────── */
.pagination { display: flex; justify-content: center; gap: 8px; margin-top: 40px; }
.page-btn {
  padding: 8px 16px;
  border: 1px solid var(--border);
  background: white;
  border-radius: var(--radius-sm);
  font-size: 0.9rem;
  cursor: pointer;
  transition: all 0.2s;
  text-decoration: none;
  color: var(--text);
  font-family: inherit;
}
.page-btn:hover, .page-btn.active { background: var(--primary); color: white; border-color: var(--primary); }

/* ── POST DETAIL ─────────────────────────────────────────────────────────── */
.post-header { background: var(--white); padding: 48px 0 32px; border-bottom: 1px solid var(--border); }
.post-header-meta { display: flex; align-items: center; gap: 10px; margin-bottom: 16px; flex-wrap: wrap; }
.post-category { background: var(--primary); color: white; padding: 4px 14px; border-radius: 20px; font-size: 0.75rem; font-weight: 700; text-transform: uppercase; }
.post-meta-item { color: var(--text-muted); font-size: 0.85rem; }
.post-title { font-size: 2.1rem; font-weight: 800; line-height: 1.3; color: var(--text); letter-spacing: -0.5px; }
.post-content { max-width: 780px; margin: 40px auto; padding: 0 24px; font-size: 1.05rem; line-height: 1.85; color: #2c2c2c; }
.post-content p { margin-bottom: 22px; }
.post-tags { max-width: 780px; margin: 0 auto 32px; padding: 0 24px; display: flex; gap: 8px; flex-wrap: wrap; }
.tag { padding: 4px 12px; background: var(--bg-dark); border-radius: 20px; font-size: 0.8rem; color: var(--text-muted); }

/* ── RELATED POSTS ───────────────────────────────────────────────────────── */
.related-posts { background: var(--bg); padding: 40px 24px; border-top: 1px solid var(--border); }
.related-posts h3 { max-width: 780px; margin: 0 auto 20px; font-size: 1.15rem; font-weight: 700; }
.related-grid { max-width: 780px; margin: 0 auto; display: grid; grid-template-columns: repeat(3, 1fr); gap: 16px; }
.related-card { background: white; padding: 16px; border-radius: var(--radius-sm); box-shadow: var(--shadow); }
.related-card h4 { font-size: 0.88rem; font-weight: 600; margin-top: 6px; }
.related-card h4 a:hover { color: var(--primary); }

/* ── COMMENTS ────────────────────────────────────────────────────────────── */
.comments-section { max-width: 780px; margin: 0 auto; padding: 40px 24px 60px; }
.comments-section h3 { font-size: 1.25rem; font-weight: 700; margin-bottom: 24px; }
.comment-card { background: white; padding: 20px; border-radius: var(--radius-sm); margin-bottom: 14px; box-shadow: var(--shadow); border-left: 4px solid var(--primary); }
.comment-author { font-weight: 700; color: var(--primary); margin-bottom: 3px; }
.comment-date { font-size: 0.77rem; color: var(--text-muted); margin-bottom: 10px; }
.comment-content { color: var(--text); font-size: 0.93rem; line-height: 1.6; }
.comment-form { background: white; padding: 28px; border-radius: var(--radius); box-shadow: var(--shadow); margin-top: 32px; }
.comment-form h4 { font-size: 1.05rem; font-weight: 700; margin-bottom: 20px; }

/* ── FORMS ───────────────────────────────────────────────────────────────── */
.form-group { margin-bottom: 20px; }
.form-group label { display: block; font-weight: 600; font-size: 0.88rem; margin-bottom: 7px; color: var(--text); }
.form-group input,
.form-group textarea,
.form-group select {
  width: 100%;
  padding: 11px 15px;
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  font-size: 0.93rem;
  font-family: inherit;
  color: var(--text);
  transition: border-color 0.2s;
  outline: none;
  background: white;
}
.form-group input:focus,
.form-group textarea:focus,
.form-group select:focus { border-color: var(--primary); box-shadow: 0 0 0 3px rgba(45,106,79,0.1); }
.form-group textarea { resize: vertical; min-height: 110px; }

/* ── BUTTONS ─────────────────────────────────────────────────────────────── */
.btn { display: inline-block; padding: 11px 26px; border-radius: var(--radius-sm); font-weight: 600; font-size: 0.93rem; cursor: pointer; border: none; transition: all 0.2s; text-decoration: none; font-family: inherit; }
.btn-primary { background: var(--primary); color: white; }
.btn-primary:hover { background: var(--primary-dark); }
.btn-danger { background: #dc3545; color: white; padding: 6px 13px; font-size: 0.8rem; }
.btn-danger:hover { background: #c82333; }
.btn-edit { background: var(--primary-light); color: white; padding: 6px 13px; font-size: 0.8rem; }
.btn-edit:hover { background: var(--primary); }

/* ── STATIC PAGES (ABOUT / CONTACT / PODCAST) ───────────────────────────── */
.page-hero { background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%); color: white; padding: 60px 24px; text-align: center; }
.page-hero h1 { font-size: 2rem; font-weight: 800; margin-bottom: 12px; }
.page-hero p { opacity: 0.85; max-width: 500px; margin: 0 auto; }

.about-content { max-width: 800px; margin: 48px auto; padding: 0 24px; }
.about-content h2 { font-size: 1.45rem; font-weight: 700; color: var(--primary); margin: 32px 0 14px; }
.about-content p { color: #444; line-height: 1.85; margin-bottom: 18px; font-size: 1rem; }
.values-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin-top: 40px; }
.value-card { background: white; padding: 28px 20px; border-radius: var(--radius); box-shadow: var(--shadow); text-align: center; }
.value-icon { font-size: 2.2rem; margin-bottom: 12px; }
.value-card h3 { font-size: 1rem; font-weight: 700; color: var(--primary); margin-bottom: 8px; }
.value-card p { font-size: 0.87rem; color: var(--text-muted); }

.contact-content { max-width: 580px; margin: 48px auto; padding: 0 24px; }
.contact-card { background: white; padding: 36px; border-radius: var(--radius); box-shadow: var(--shadow); }
.contact-card h2 { font-size: 1.4rem; font-weight: 700; margin-bottom: 8px; }
.contact-card > p { color: var(--text-muted); margin-bottom: 28px; }

.podcast-content { max-width: 800px; margin: 48px auto; padding: 0 24px 60px; }
.podcast-card { background: white; padding: 24px; border-radius: var(--radius); box-shadow: var(--shadow); margin-bottom: 22px; display: flex; gap: 20px; align-items: flex-start; }
.podcast-number { background: var(--primary); color: white; width: 48px; height: 48px; border-radius: 50%; display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 1.1rem; flex-shrink: 0; }
.podcast-info h3 { font-size: 1.05rem; font-weight: 700; margin-bottom: 8px; }
.podcast-info p { color: var(--text-muted); font-size: 0.88rem; margin-bottom: 14px; }
.podcast-info audio { width: 100%; }

.search-content { max-width: 900px; margin: 40px auto; padding: 0 24px 60px; }
.search-result { background: white; padding: 22px; border-radius: var(--radius-sm); margin-bottom: 14px; box-shadow: var(--shadow); border-left: 4px solid transparent; transition: border-color 0.2s; }
.search-result:hover { border-left-color: var(--primary); }
.search-result h3 { font-size: 1.05rem; font-weight: 700; margin-bottom: 7px; }
.search-result h3 a:hover { color: var(--primary); }
.search-result p { color: var(--text-muted); font-size: 0.88rem; }
.no-results { text-align: center; padding: 60px; color: var(--text-muted); }
.no-results h3 { font-size: 1.3rem; margin-bottom: 8px; }

/* ── ADMIN LOGIN ─────────────────────────────────────────────────────────── */
.login-page { min-height: 100vh; background: linear-gradient(135deg, var(--primary) 0%, var(--primary-dark) 100%); display: flex; align-items: center; justify-content: center; padding: 24px; }
.login-card { background: white; padding: 48px 40px; border-radius: var(--radius); box-shadow: 0 20px 60px rgba(0,0,0,0.25); width: 100%; max-width: 400px; }
.login-logo { text-align: center; margin-bottom: 32px; }
.login-logo h1 { font-size: 1.9rem; font-weight: 800; color: var(--primary); }
.login-logo h1 span { color: var(--accent); }
.login-logo p { color: var(--text-muted); font-size: 0.88rem; margin-top: 4px; }
.error-msg { background: #fee2e2; color: #dc2626; padding: 11px 15px; border-radius: var(--radius-sm); font-size: 0.88rem; margin-bottom: 20px; border-left: 4px solid #dc2626; }

/* ── ADMIN DASHBOARD ─────────────────────────────────────────────────────── */
.admin-navbar { background: var(--primary-dark); color: white; padding: 0 24px; height: 60px; display: flex; align-items: center; justify-content: space-between; }
.admin-brand { font-size: 1.2rem; font-weight: 700; }
.admin-brand span { color: var(--accent); }
.admin-nav-links { display: flex; gap: 16px; align-items: center; }
.admin-nav-links a { color: rgba(255,255,255,0.75); font-size: 0.88rem; transition: color 0.2s; text-decoration: none; }
.admin-nav-links a:hover { color: white; }
.btn-logout { background: rgba(255,255,255,0.15); color: white; padding: 6px 16px; border-radius: var(--radius-sm); font-size: 0.83rem; transition: background 0.2s; }
.btn-logout:hover { background: rgba(255,255,255,0.25); }

.admin-content { max-width: 1100px; margin: 32px auto; padding: 0 24px; }
.admin-header { display: flex; justify-content: space-between; align-items: center; margin-bottom: 28px; }
.admin-header h1 { font-size: 1.5rem; font-weight: 700; }

.stats-grid { display: grid; grid-template-columns: repeat(4, 1fr); gap: 16px; margin-bottom: 32px; }
.stat-card { background: white; padding: 24px; border-radius: var(--radius); box-shadow: var(--shadow); text-align: center; border-top: 4px solid var(--primary); }
.stat-card:nth-child(2) { border-top-color: var(--primary-light); }
.stat-card:nth-child(3) { border-top-color: var(--accent); }
.stat-card:nth-child(4) { border-top-color: var(--accent-dark); }
.stat-number { font-size: 2.2rem; font-weight: 800; color: var(--primary); }
.stat-label { font-size: 0.83rem; color: var(--text-muted); margin-top: 4px; }

.posts-table-card { background: white; border-radius: var(--radius); box-shadow: var(--shadow); overflow: hidden; }
.table-header { padding: 18px 24px; border-bottom: 1px solid var(--border); font-weight: 700; font-size: 0.95rem; }
table { width: 100%; border-collapse: collapse; }
th { background: var(--bg); padding: 11px 16px; text-align: left; font-size: 0.77rem; font-weight: 700; text-transform: uppercase; color: var(--text-muted); letter-spacing: 0.5px; }
td { padding: 13px 16px; border-bottom: 1px solid var(--border); font-size: 0.88rem; vertical-align: middle; }
tr:last-child td { border-bottom: none; }
tr:hover td { background: rgba(45,106,79,0.02); }
.badge { display: inline-block; padding: 3px 10px; border-radius: 20px; font-size: 0.73rem; font-weight: 700; }
.badge-published { background: #d1fae5; color: #065f46; }
.badge-draft { background: #fef3c7; color: #92400e; }

.admin-form-card { background: white; border-radius: var(--radius); box-shadow: var(--shadow); padding: 36px; }
.admin-form-card h2 { font-size: 1.25rem; font-weight: 700; margin-bottom: 28px; }
.form-row { display: grid; grid-template-columns: 1fr 1fr; gap: 20px; }

/* ── FOOTER ──────────────────────────────────────────────────────────────── */
footer { background: var(--primary-dark); color: rgba(255,255,255,0.65); text-align: center; padding: 32px 24px; margin-top: 60px; font-size: 0.88rem; }
footer strong { color: white; }

/* ── RESPONSIVE ──────────────────────────────────────────────────────────── */
@media (max-width: 900px) {
  .posts-grid { grid-template-columns: repeat(2, 1fr); }
  .stats-grid { grid-template-columns: repeat(2, 1fr); }
}
@media (max-width: 600px) {
  .posts-grid { grid-template-columns: 1fr; }
  .values-grid { grid-template-columns: 1fr; }
  .related-grid { grid-template-columns: 1fr; }
  .form-row { grid-template-columns: 1fr; }
  .hero h1 { font-size: 1.8rem; }
  .post-title { font-size: 1.5rem; }
  .navbar-search { display: none; }
  .stats-grid { grid-template-columns: repeat(2, 1fr); }
}
```

---

## STEP 9 — Create views/partials/navbar.ejs

**Concept:** EJS partials allow you to write a piece of HTML once and include it in multiple pages using `<%- include('../partials/navbar') %>`. This avoids copy-pasting the same navbar into every file. If you change the navbar, you change it in one place and all pages update.

**Action: First create the folder** — inside your `views/` folder, create a new folder named `partials`.

**File: `views/partials/navbar.ejs`**  
**Action: Create this as a new file inside `views/partials/`**

```html
<nav class="navbar">
  <div class="navbar-inner">
    <a href="/" class="navbar-brand">Mind<span>Scribe</span></a>
    <ul class="navbar-links">
      <li><a href="/">Home</a></li>
      <li><a href="/about">About</a></li>
      <li><a href="/podcast">Podcast</a></li>
      <li><a href="/contact">Contact</a></li>
    </ul>
    <form class="navbar-search" action="/search" method="POST">
      <input type="text" name="query" placeholder="Search posts..." />
      <button type="submit" class="btn-search">Search</button>
    </form>
  </div>
</nav>
```

---

## STEP 10 — Replace views/user/home.ejs

**File: `views/user/home.ejs`**  
**Action: Replace the entire file**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>MindScribe — Ideas Worth Writing</title>
  <link rel="stylesheet" href="/style.css" />
</head>
<body>

<%- include('../partials/navbar') %>

<div class="hero">
  <h1>Ideas Worth <span>Writing.</span></h1>
  <p>Stories Worth Reading.</p>
</div>

<div class="categories">
  <div class="categories-inner">
    <a href="/" class="cat-btn <%= !selectedCategory ? 'active' : '' %>">All</a>
    <% categories.forEach(cat => { %>
      <a href="/?category=<%= encodeURIComponent(cat) %>"
         class="cat-btn <%= selectedCategory === cat ? 'active' : '' %>"><%= cat %></a>
    <% }) %>
  </div>
</div>

<div class="posts-section">
  <div class="container">
    <h2 class="section-title">
      <%= selectedCategory ? selectedCategory + ' Posts' : 'Latest Posts' %>
    </h2>

    <% if (posts.length === 0) { %>
      <div style="text-align:center; padding:60px; color:var(--text-muted);">
        <p style="font-size:3rem; margin-bottom:16px;">📭</p>
        <h3 style="margin-bottom:8px;">No posts found</h3>
        <p>Check back soon for new content!</p>
      </div>
    <% } else { %>
      <div class="posts-grid">
        <% posts.forEach(post => { %>
          <%
            const icons = {
              'Technology':       '💻',
              'Productivity':     '⚡',
              'Student Life':     '🎓',
              'Books & Learning': '📚',
              'Project Showcase': '🚀'
            };
            const icon = icons[post.category] || '📝';
          %>
          <div class="post-card">
            <div class="post-card-img"><%= icon %></div>
            <div class="post-card-body">
              <span class="post-card-category"><%= post.category %></span>
              <h3><a href="/post/<%= post._id %>"><%= post.title %></a></h3>
              <p><%= post.excerpt || post.content.substring(0, 120) + '...' %></p>
              <div class="post-card-meta">
                <span><%= post.createdAt.toLocaleDateString('en-IN', { day:'numeric', month:'short', year:'numeric' }) %></span>
                <span class="read-time">📖 <%= post.readingTime %> min read</span>
              </div>
            </div>
          </div>
        <% }) %>
      </div>
    <% } %>

    <% if (totalPages > 1) { %>
      <div class="pagination">
        <% if (currentPage > 1) { %>
          <a href="/?page=<%= currentPage - 1 %><%= selectedCategory ? '&category=' + encodeURIComponent(selectedCategory) : '' %>"
             class="page-btn">← Prev</a>
        <% } %>
        <% for (let i = 1; i <= totalPages; i++) { %>
          <a href="/?page=<%= i %><%= selectedCategory ? '&category=' + encodeURIComponent(selectedCategory) : '' %>"
             class="page-btn <%= i === currentPage ? 'active' : '' %>"><%= i %></a>
        <% } %>
        <% if (currentPage < totalPages) { %>
          <a href="/?page=<%= currentPage + 1 %><%= selectedCategory ? '&category=' + encodeURIComponent(selectedCategory) : '' %>"
             class="page-btn">Next →</a>
        <% } %>
      </div>
    <% } %>
  </div>
</div>

<footer>
  <p>© 2024 <strong>MindScribe</strong> — Ideas Worth Writing. Stories Worth Reading.</p>
</footer>

</body>
</html>
```

---

## STEP 11 — Replace views/user/post.ejs

**File: `views/user/post.ejs`**  
**Action: Replace the entire file**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title><%= post.title %> — MindScribe</title>
  <link rel="stylesheet" href="/style.css" />
</head>
<body>

<%- include('../partials/navbar') %>

<div class="post-header">
  <div class="container">
    <div class="post-header-meta">
      <span class="post-category"><%= post.category %></span>
      <span class="post-meta-item">By <%= post.author %></span>
      <span class="post-meta-item">•</span>
      <span class="post-meta-item">
        <%= post.createdAt.toLocaleDateString('en-IN', { day:'numeric', month:'long', year:'numeric' }) %>
      </span>
      <span class="post-meta-item">•</span>
      <span class="post-meta-item">📖 <%= post.readingTime %> min read</span>
      <span class="post-meta-item">•</span>
      <span class="post-meta-item">👁 <%= post.views %> views</span>
    </div>
    <h1 class="post-title"><%= post.title %></h1>
  </div>
</div>

<div class="post-content">
  <% post.content.split('\n').forEach(para => { %>
    <% if (para.trim()) { %><p><%= para %></p><% } %>
  <% }) %>
</div>

<% if (post.tags && post.tags.length > 0) { %>
  <div class="post-tags">
    <% post.tags.forEach(tag => { %>
      <span class="tag">#<%= tag %></span>
    <% }) %>
  </div>
<% } %>

<% if (relatedPosts.length > 0) { %>
  <div class="related-posts">
    <h3>More in <%= post.category %></h3>
    <div class="related-grid">
      <% relatedPosts.forEach(rp => { %>
        <div class="related-card">
          <span class="post-card-category"><%= rp.category %></span>
          <h4><a href="/post/<%= rp._id %>"><%= rp.title %></a></h4>
        </div>
      <% }) %>
    </div>
  </div>
<% } %>

<div class="comments-section">
  <h3>Comments (<%= comments.length %>)</h3>

  <% if (comments.length === 0) { %>
    <p style="color:var(--text-muted); margin-bottom:24px;">No comments yet — be the first to share your thoughts!</p>
  <% } else { %>
    <% comments.forEach(comment => { %>
      <div class="comment-card">
        <div class="comment-author"><%= comment.name %></div>
        <div class="comment-date">
          <%= comment.createdAt.toLocaleDateString('en-IN', { day:'numeric', month:'short', year:'numeric' }) %>
        </div>
        <div class="comment-content"><%= comment.content %></div>
      </div>
    <% }) %>
  <% } %>

  <div class="comment-form">
    <h4>Leave a Comment</h4>
    <form action="/comment/<%= post._id %>" method="POST">
      <div class="form-group">
        <label>Your Name</label>
        <input type="text" name="name" placeholder="Enter your name" required />
      </div>
      <div class="form-group">
        <label>Your Comment</label>
        <textarea name="content" placeholder="Write your comment here..." rows="4" required></textarea>
      </div>
      <button type="submit" class="btn btn-primary">Post Comment</button>
    </form>
  </div>
</div>

<footer>
  <p>© 2024 <strong>MindScribe</strong> — Ideas Worth Writing. Stories Worth Reading.</p>
</footer>

</body>
</html>
```

---

## STEP 12 — Replace views/user/about.ejs

**File: `views/user/about.ejs`**  
**Action: Replace the entire file**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>About — MindScribe</title>
  <link rel="stylesheet" href="/style.css" />
</head>
<body>

<%- include('../partials/navbar') %>

<div class="page-hero">
  <h1>About MindScribe</h1>
  <p>A space for curious minds who believe ideas are worth sharing.</p>
</div>

<div class="about-content">
  <h2>Our Story</h2>
  <p>
    MindScribe started as a simple idea: create a space where students, developers, and lifelong
    learners could share genuine knowledge and real experiences. Not polished marketing content —
    honest thoughts, honest struggles, and honest wins.
  </p>
  <p>
    Built during a Full Stack Web Development internship at Vrishanksoft (OPC) Pvt. Ltd., MindScribe
    grew from a basic blog platform into a content hub for students and developers. Every post here
    is written to help someone think clearer, learn faster, or feel less alone in their journey.
  </p>

  <h2>What We Cover</h2>
  <p>
    From web development tutorials to productivity techniques, from honest book reviews to the
    realities of student life — MindScribe covers topics that actually matter to people building
    their careers and knowledge base. We focus on Technology, Productivity, Student Life,
    Books & Learning, and Project Showcases.
  </p>

  <div class="values-grid">
    <div class="value-card">
      <div class="value-icon">✍️</div>
      <h3>Write Honestly</h3>
      <p>Real experiences over polished content. We share what we actually learn, including failures.</p>
    </div>
    <div class="value-card">
      <div class="value-icon">🧠</div>
      <h3>Think Deeply</h3>
      <p>Every post aims to leave you with something worth thinking about, not just skimming over.</p>
    </div>
    <div class="value-card">
      <div class="value-icon">🌱</div>
      <h3>Grow Always</h3>
      <p>We believe learning never stops. Every post here is evidence of that ongoing journey.</p>
    </div>
  </div>
</div>

<footer>
  <p>© 2024 <strong>MindScribe</strong> — Ideas Worth Writing. Stories Worth Reading.</p>
</footer>

</body>
</html>
```

---

## STEP 13 — Replace views/user/contact.ejs

**File: `views/user/contact.ejs`**  
**Action: Replace the entire file**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Contact — MindScribe</title>
  <link rel="stylesheet" href="/style.css" />
</head>
<body>

<%- include('../partials/navbar') %>

<div class="page-hero">
  <h1>Get In Touch</h1>
  <p>Have a story to share or a question to ask? We would love to hear from you.</p>
</div>

<div class="contact-content">
  <div class="contact-card">
    <h2>Send a Message</h2>
    <p>Fill out the form below and we will get back to you as soon as possible.</p>
    <form>
      <div class="form-group">
        <label>Your Name</label>
        <input type="text" placeholder="Enter your name" />
      </div>
      <div class="form-group">
        <label>Email Address</label>
        <input type="email" placeholder="your@email.com" />
      </div>
      <div class="form-group">
        <label>Subject</label>
        <input type="text" placeholder="What is this about?" />
      </div>
      <div class="form-group">
        <label>Message</label>
        <textarea placeholder="Tell us what is on your mind..." rows="5"></textarea>
      </div>
      <button type="button" class="btn btn-primary" style="width:100%;">Send Message</button>
    </form>
  </div>
</div>

<footer>
  <p>© 2024 <strong>MindScribe</strong> — Ideas Worth Writing. Stories Worth Reading.</p>
</footer>

</body>
</html>
```

---

## STEP 14 — Replace views/user/podcast.ejs

**File: `views/user/podcast.ejs`**  
**Action: Replace the entire file**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Podcast — MindScribe</title>
  <link rel="stylesheet" href="/style.css" />
</head>
<body>

<%- include('../partials/navbar') %>

<div class="page-hero">
  <h1>MindScribe Podcast</h1>
  <p>Conversations about tech, learning, and the student journey. Listen anywhere.</p>
</div>

<div class="podcast-content">
  <div class="podcast-card">
    <div class="podcast-number">1</div>
    <div class="podcast-info">
      <h3>Episode 1: The Developer Mindset — Starting From Zero</h3>
      <p>
        In our first episode, we explore how to build the right mindset when starting your programming
        journey with zero experience. From imposter syndrome to your first working project — the real story.
      </p>
      <audio controls>
        <source src="#" type="audio/mpeg" />
        Your browser does not support the audio element.
      </audio>
    </div>
  </div>

  <div class="podcast-card">
    <div class="podcast-number">2</div>
    <div class="podcast-info">
      <h3>Episode 2: Study Smarter — How Toppers Actually Study</h3>
      <p>
        We break down the study habits and techniques used by consistently high-achieving students.
        Spoiler: it is not about studying more hours — it is about studying better and smarter.
      </p>
      <audio controls>
        <source src="#" type="audio/mpeg" />
        Your browser does not support the audio element.
      </audio>
    </div>
  </div>

  <div class="podcast-card">
    <div class="podcast-number">3</div>
    <div class="podcast-info">
      <h3>Episode 3: Tech Talk — Is AI Going to Replace Developers?</h3>
      <p>
        One of the most asked questions in 2024. We look at what AI can and cannot do, and why
        developers who adapt and learn will thrive rather than be replaced.
      </p>
      <audio controls>
        <source src="#" type="audio/mpeg" />
        Your browser does not support the audio element.
      </audio>
    </div>
  </div>
</div>

<footer>
  <p>© 2024 <strong>MindScribe</strong> — Ideas Worth Writing. Stories Worth Reading.</p>
</footer>

</body>
</html>
```

---

## STEP 15 — Replace views/user/search.ejs

**File: `views/user/search.ejs`**  
**Action: Replace the entire file**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Search: <%= query %> — MindScribe</title>
  <link rel="stylesheet" href="/style.css" />
</head>
<body>

<%- include('../partials/navbar') %>

<div class="search-content">
  <% if (posts.length > 0) { %>
    <div style="margin-bottom:24px;">
      <h2 style="font-size:1.4rem; font-weight:700;">
        Found <%= posts.length %> result<%= posts.length !== 1 ? 's' : '' %> for
        "<%= query %>"
      </h2>
    </div>
    <% posts.forEach(post => { %>
      <div class="search-result">
        <div style="display:flex; align-items:center; gap:10px; margin-bottom:8px;">
          <span class="post-card-category"><%= post.category %></span>
          <span style="color:var(--text-muted); font-size:0.8rem;">📖 <%= post.readingTime %> min read</span>
        </div>
        <h3><a href="/post/<%= post._id %>"><%= post.title %></a></h3>
        <p><%= post.excerpt || post.content.substring(0, 160) + '...' %></p>
      </div>
    <% }) %>
  <% } else { %>
    <div class="no-results">
      <p style="font-size:3rem; margin-bottom:12px;">🔍</p>
      <h3>No results for "<%= query %>"</h3>
      <p style="margin-top:8px;">Try different keywords or browse by category.</p>
      <a href="/" class="btn btn-primary" style="margin-top:20px; display:inline-block;">
        Browse All Posts
      </a>
    </div>
  <% } %>
</div>

<footer>
  <p>© 2024 <strong>MindScribe</strong> — Ideas Worth Writing. Stories Worth Reading.</p>
</footer>

</body>
</html>
```

---

## STEP 16 — Replace views/admin/login.ejs

**File: `views/admin/login.ejs`**  
**Action: Replace the entire file**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Admin Login — MindScribe</title>
  <link rel="stylesheet" href="/style.css" />
</head>
<body>

<div class="login-page">
  <div class="login-card">
    <div class="login-logo">
      <h1>Mind<span>Scribe</span></h1>
      <p>Admin Dashboard</p>
    </div>

    <% if (error) { %>
      <div class="error-msg"><%= error %></div>
    <% } %>

    <form action="/admin" method="POST">
      <div class="form-group">
        <label>Username</label>
        <input type="text" name="username" placeholder="Enter username" required autofocus />
      </div>
      <div class="form-group">
        <label>Password</label>
        <input type="password" name="password" placeholder="Enter password" required />
      </div>
      <button type="submit" class="btn btn-primary" style="width:100%; margin-top:8px;">
        Login to Dashboard
      </button>
    </form>

    <p style="text-align:center; margin-top:20px;">
      <a href="/" style="color:var(--text-muted); font-size:0.85rem;">← Back to Blog</a>
    </p>
  </div>
</div>

</body>
</html>
```

---

## STEP 17 — Replace views/admin/dashboard.ejs

**File: `views/admin/dashboard.ejs`**  
**Action: Replace the entire file**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Dashboard — MindScribe Admin</title>
  <link rel="stylesheet" href="/style.css" />
</head>
<body>

<nav class="admin-navbar">
  <div class="admin-brand">Mind<span>Scribe</span> Admin</div>
  <div class="admin-nav-links">
    <a href="/">View Blog</a>
    <a href="/logout" class="btn-logout">Logout</a>
  </div>
</nav>

<div class="admin-content">
  <div class="admin-header">
    <h1>Dashboard</h1>
    <a href="/add" class="btn btn-primary">+ New Post</a>
  </div>

  <div class="stats-grid">
    <div class="stat-card">
      <div class="stat-number"><%= totalPosts %></div>
      <div class="stat-label">Total Posts</div>
    </div>
    <div class="stat-card">
      <div class="stat-number"><%= publishedPosts %></div>
      <div class="stat-label">Published</div>
    </div>
    <div class="stat-card">
      <div class="stat-number"><%= draftPosts %></div>
      <div class="stat-label">Drafts</div>
    </div>
    <div class="stat-card">
      <div class="stat-number"><%= totalComments %></div>
      <div class="stat-label">Comments</div>
    </div>
  </div>

  <div class="posts-table-card">
    <div class="table-header">All Posts</div>
    <table>
      <thead>
        <tr>
          <th>Title</th>
          <th>Category</th>
          <th>Status</th>
          <th>Views</th>
          <th>Date</th>
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        <% posts.forEach(post => { %>
          <tr>
            <td style="max-width:280px; font-weight:600;"><%= post.title %></td>
            <td><%= post.category %></td>
            <td><span class="badge badge-<%= post.status %>"><%= post.status %></span></td>
            <td><%= post.views %></td>
            <td><%= post.createdAt.toLocaleDateString('en-IN') %></td>
            <td>
              <div style="display:flex; gap:8px; align-items:center;">
                <a href="/edit/<%= post._id %>" class="btn btn-edit">Edit</a>
                <form action="/delete/<%= post._id %>" method="POST"
                      onsubmit="return confirm('Delete this post?')">
                  <button type="submit" class="btn btn-danger">Delete</button>
                </form>
              </div>
            </td>
          </tr>
        <% }) %>
      </tbody>
    </table>
  </div>
</div>

</body>
</html>
```

---

## STEP 18 — Replace views/admin/add.ejs

**File: `views/admin/add.ejs`**  
**Action: Replace the entire file**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Add Post — MindScribe Admin</title>
  <link rel="stylesheet" href="/style.css" />
</head>
<body>

<nav class="admin-navbar">
  <div class="admin-brand">Mind<span>Scribe</span> Admin</div>
  <div class="admin-nav-links">
    <a href="/dashboard">← Dashboard</a>
    <a href="/logout" class="btn-logout">Logout</a>
  </div>
</nav>

<div class="admin-content">
  <div class="admin-form-card">
    <h2>Create New Post</h2>
    <form action="/add" method="POST">

      <div class="form-group">
        <label>Post Title *</label>
        <input type="text" name="title" placeholder="Enter a clear and descriptive title..." required />
      </div>

      <div class="form-row">
        <div class="form-group">
          <label>Category *</label>
          <select name="category" required>
            <% categories.forEach(cat => { %>
              <option value="<%= cat %>"><%= cat %></option>
            <% }) %>
          </select>
        </div>
        <div class="form-group">
          <label>Status</label>
          <select name="status">
            <option value="published">Published</option>
            <option value="draft">Draft</option>
          </select>
        </div>
      </div>

      <div class="form-group">
        <label>Excerpt (Short Preview)</label>
        <input type="text" name="excerpt"
               placeholder="Brief summary shown on the home page (optional — auto-generated if empty)" />
      </div>

      <div class="form-group">
        <label>Content *</label>
        <textarea name="content" rows="14"
                  placeholder="Write your post content here. Use blank lines to separate paragraphs."
                  required></textarea>
      </div>

      <div class="form-group">
        <label>Tags (comma separated)</label>
        <input type="text" name="tags" placeholder="nodejs, webdev, beginners" />
      </div>

      <div style="display:flex; gap:12px;">
        <button type="submit" class="btn btn-primary">Publish Post</button>
        <a href="/dashboard" class="btn" style="background:var(--bg-dark); color:var(--text);">Cancel</a>
      </div>

    </form>
  </div>
</div>

</body>
</html>
```

---

## STEP 19 — Replace views/admin/edit.ejs

**File: `views/admin/edit.ejs`**  
**Action: Replace the entire file**

```html
<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>Edit Post — MindScribe Admin</title>
  <link rel="stylesheet" href="/style.css" />
</head>
<body>

<nav class="admin-navbar">
  <div class="admin-brand">Mind<span>Scribe</span> Admin</div>
  <div class="admin-nav-links">
    <a href="/dashboard">← Dashboard</a>
    <a href="/logout" class="btn-logout">Logout</a>
  </div>
</nav>

<div class="admin-content">
  <div class="admin-form-card">
    <h2>Edit Post</h2>
    <form action="/edit/<%= post._id %>" method="POST">

      <div class="form-group">
        <label>Post Title *</label>
        <input type="text" name="title" value="<%= post.title %>" required />
      </div>

      <div class="form-row">
        <div class="form-group">
          <label>Category *</label>
          <select name="category" required>
            <% categories.forEach(cat => { %>
              <option value="<%= cat %>" <%= post.category === cat ? 'selected' : '' %>><%= cat %></option>
            <% }) %>
          </select>
        </div>
        <div class="form-group">
          <label>Status</label>
          <select name="status">
            <option value="published" <%= post.status === 'published' ? 'selected' : '' %>>Published</option>
            <option value="draft"     <%= post.status === 'draft'     ? 'selected' : '' %>>Draft</option>
          </select>
        </div>
      </div>

      <div class="form-group">
        <label>Excerpt</label>
        <input type="text" name="excerpt" value="<%= post.excerpt || '' %>" />
      </div>

      <div class="form-group">
        <label>Content *</label>
        <textarea name="content" rows="14" required><%= post.content %></textarea>
      </div>

      <div class="form-group">
        <label>Tags (comma separated)</label>
        <input type="text" name="tags" value="<%= post.tags ? post.tags.join(', ') : '' %>" />
      </div>

      <div style="display:flex; gap:12px;">
        <button type="submit" class="btn btn-primary">Save Changes</button>
        <a href="/dashboard" class="btn" style="background:var(--bg-dark); color:var(--text);">Cancel</a>
      </div>

    </form>
  </div>
</div>

</body>
</html>
```

---

## STEP 20 — Run seed.js

**Concept:** This one-time script connects to MongoDB, clears old data, inserts 10 real blog posts, and creates the admin user with a hashed password. Run it only once.

**In terminal:**
```
node seed.js
```

**Expected output:**
```
Connected to MongoDB for seeding...
Cleared existing data
10 blog posts seeded successfully
Admin user created — username: admin  password: admin123
Seeding complete! Now run: node app.js
```

**Check in MongoDB Compass:** Refresh your connection — you should see a new database named `mindscribe` with collections: `posts`, `admins`.

---

## STEP 21 — Start the Server

**In terminal:**
```
node app.js
```

**Expected output:**
```
Connected to MongoDB
MindScribe running at http://localhost:3000
```

**Open in browser:** `http://localhost:3000`

**Admin login:** Go to `http://localhost:3000/admin`  
Username: `admin`  
Password: `admin123`

---

## STEP 22 — Take 6 Screenshots for Report

Open `http://localhost:3000` in a full browser window. For each screenshot:
- Use `Windows + Shift + S` (Snipping Tool) or press `F12` then toggle device toolbar for a clean view
- Crop to show the full page clearly

| # | Snapshot | URL | What to Show |
|---|----------|-----|--------------|
| 1 | User Home Page | `/` | Full home with post cards, hero, categories |
| 2 | Admin Login Page | `/admin` | Login form |
| 3 | Admin Dashboard | `/dashboard` (after login) | Stats cards + posts table |
| 4 | Add New Post | `/add` | The add post form |
| 5 | Edit Post | `/edit/[any-id]` | The edit form pre-filled |
| 6 | Search Results | Search for "nodejs" | Results page |

**Tip:** Click a post to see the full post detail with comments — this page looks great and is worth showing as a bonus screenshot.

---

## Summary of New Login Credentials

| Field | Value |
|-------|-------|
| Username | admin |
| Password | admin123 |
| Database | mindscribe |
| Port | 3000 |

---

## Folder Structure After All Steps

```
Blog Platform/
├── .env                     ← NEW
├── app.js                   ← REPLACED
├── seed.js                  ← NEW
├── package.json
├── models/
│   ├── Post.js              ← REPLACED
│   ├── Comment.js           ← NEW
│   └── Admin.js             ← NEW
├── public/
│   └── style.css            ← REPLACED
└── views/
    ├── partials/
    │   └── navbar.ejs       ← NEW
    ├── user/
    │   ├── home.ejs         ← REPLACED
    │   ├── post.ejs         ← REPLACED
    │   ├── about.ejs        ← REPLACED
    │   ├── contact.ejs      ← REPLACED
    │   ├── podcast.ejs      ← REPLACED
    │   └── search.ejs       ← REPLACED
    └── admin/
        ├── login.ejs        ← REPLACED
        ├── dashboard.ejs    ← REPLACED
        ├── add.ejs          ← REPLACED
        └── edit.ejs         ← REPLACED
```

---

*Guide prepared for MindScribe Blog Platform upgrade — GSSSIETW ECE Internship Project 2024*
