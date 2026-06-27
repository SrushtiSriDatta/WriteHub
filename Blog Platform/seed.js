require('dotenv').config();
const mongoose = require('mongoose');
const bcrypt   = require('bcryptjs');
const Post     = require('./models/Post');
const Admin    = require('./models/Admin');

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

The biggest lesson is this: do not wait until you know everything before building. Build first, learn as problems arise. Your first full-stack app does not need to be perfect. It just needs to work.`,
    tags: ['nodejs', 'expressjs', 'mongodb', 'beginners', 'webdev'],
    readingTime: 6,
    author: 'WriteHub Team',
    status: 'published'
  },
  {
    title: 'The Pomodoro Technique: Does It Actually Work?',
    category: 'Productivity',
    excerpt: 'An honest review of the popular time management method after using it for three months during exam season.',
    content: `The Pomodoro Technique is deceptively simple: work for 25 minutes, take a 5-minute break, then repeat. After four cycles, take a longer break of 15 to 30 minutes. I tried it for three months during exam season, and the results genuinely surprised me.

What actually worked well: the forced breaks prevented the mental fatigue I used to feel after hours of continuous studying. Knowing I only had to focus for 25 minutes made it much easier to start on boring or difficult subjects.

What did not work: creative tasks and deep coding sessions were constantly interrupted. Some problems need more than 25 minutes of uninterrupted focus to properly solve.

My honest verdict: use Pomodoro for memorization-heavy tasks, reading, and revision. Skip it for complex problem-solving or creative work. It is a tool, not a universal solution.`,
    tags: ['productivity', 'studytips', 'timemanagement'],
    readingTime: 4,
    author: 'WriteHub Team',
    status: 'published'
  },
  {
    title: '5 VS Code Extensions Every Developer Needs in 2025',
    category: 'Technology',
    excerpt: 'These five extensions will make your development workflow significantly faster and more enjoyable.',
    content: `After using VS Code for over two years and trying dozens of extensions, these five have made the biggest difference in my daily workflow. Every developer from beginner to senior will benefit from each of these.

Prettier - Code Formatter automatically formats your code every time you save. No more manually fixing indentation or arguing about code style. Set it once and forget it.

GitLens supercharges VS Code's built-in Git capabilities. It shows you exactly who changed what, when, and why — inline as you read the code. Incredibly useful for understanding codebases.

Thunder Client is a lightweight REST API client built directly into VS Code. No need to switch to Postman or any external tool. Test your APIs right next to your code.

Error Lens displays error and warning messages inline next to the actual code line. You see problems the moment they happen, which dramatically speeds up debugging.

Path Intellisense autocompletes file paths as you type them. When you work with projects that have dozens of nested folders, this saves significant time and prevents frustrating typos.`,
    tags: ['vscode', 'tools', 'developer', 'productivity'],
    readingTime: 5,
    author: 'WriteHub Team',
    status: 'published'
  },
  {
    title: 'What Nobody Tells You About Final Year Engineering',
    category: 'Student Life',
    excerpt: 'The honest truths about the final year of engineering that seniors never share with juniors.',
    content: `Final year engineering sounds exciting from the outside. Projects, internships, placements, freedom. But there are things seniors rarely warn you about, and knowing them early can save you a lot of stress.

The placement process starts much earlier than you think. Most companies visit campuses in the first semester of final year. If you wait until the second semester to prepare, you have already missed the best opportunities.

Your project matters more than your GPA to most tech companies. A working, deployed project with clean code tells an interviewer more about your abilities than a 9 CGPA with no practical work.

Internships change everything. Even a one-month internship at a small company teaches you more about real-world software development than two full semesters of college.

Manage your energy, not just your time. Final year has simultaneous demands: attendance, projects, internship applications, interviews, and exams. Decide what matters most and invest your energy there deliberately.`,
    tags: ['engineering', 'studentlife', 'placement', 'finalyear'],
    readingTime: 7,
    author: 'WriteHub Team',
    status: 'published'
  },
  {
    title: 'Atomic Habits — The One Book That Changed How I Study',
    category: 'Books & Learning',
    excerpt: 'Key takeaways from James Clear\'s bestselling book and how I applied them to transform my study routine.',
    content: `Atomic Habits by James Clear is one of those rare books that changes how you think about personal improvement entirely. The core idea is elegantly simple: focus on small improvements rather than dramatic goals, and build systems rather than chase outcomes.

The most powerful insight for students is the 1 percent rule. If you get 1 percent better at something every day, after one year you will be 37 times better. Small habits compound dramatically over time, in both directions.

Clear introduces the concept of identity-based habits. Instead of saying I want to read more books, say I am someone who reads every day. When your habits align with your identity, they become self-reinforcing.

The habit loop — cue, craving, response, reward — explains why habits stick or fail. To build a new study habit, make it obvious, attractive, easy, and satisfying. All four elements working together make the habit almost automatic within three weeks.

If you read only one book this year, make it Atomic Habits. The principles apply to fitness, coding, studying, relationships — any area where you want consistent long-term improvement.`,
    tags: ['books', 'habits', 'learning', 'selfimprovement'],
    readingTime: 5,
    author: 'WriteHub Team',
    status: 'published'
  },
  {
    title: 'Building a REST API with Node.js and Express — A Beginner\'s Guide',
    category: 'Technology',
    excerpt: 'Step-by-step guide to building your first REST API from scratch using Node.js and Express.',
    content: `A REST API is the backbone of modern web applications. It is how your frontend communicates with your backend, and how different services talk to each other. Building one with Node.js and Express is simpler than it sounds.

Start by setting up a basic Express server. Install express and run npm init, then create your main file. Three lines of code are enough to have a working server: require express, create the app object, and call app.listen with your chosen port number.

Routes are the core of any REST API. Each route handles a specific URL and HTTP method combination. GET /users returns all users. POST /users creates a new one. PUT /users/:id updates a specific one. DELETE /users/:id removes it.

Connect MongoDB using Mongoose to give your API persistent data storage. Define a schema that describes the shape of your data, then use the model to interact with the database. Mongoose methods like find, create, findByIdAndUpdate, and findByIdAndDelete handle all common operations cleanly.

Always add proper error handling to your routes. Wrap database operations in try-catch blocks and return appropriate HTTP status codes. 200 for success, 201 for created, 404 for not found, and 500 for server errors.`,
    tags: ['nodejs', 'api', 'expressjs', 'tutorial', 'mongodb'],
    readingTime: 8,
    author: 'WriteHub Team',
    status: 'published'
  },
  {
    title: 'How to Land Your First Internship With Zero Experience',
    category: 'Student Life',
    excerpt: 'A practical, honest guide to getting your first tech internship even when you have no prior work experience.',
    content: `The most frustrating catch-22 in any career is needing experience to get experience. Every internship posting seems to want candidates who already have internship experience. Here is how to break that cycle.

Your GitHub profile is your portfolio. Create projects and push them publicly. They do not need to be complex — a to-do app, a weather app, or a simple blog platform are perfectly respectable starting projects. Recruiters look at GitHub before resumes.

Apply to smaller companies. Everyone applies to big names and gets rejected. Local startups and small agencies are far more likely to take a chance on a motivated student. A smaller company also gives you more hands-on responsibility from day one.

Write a specific cover letter for each application. One sentence explaining why you are interested in that particular company goes further than a generic template. Standing out requires demonstrating that you actually know what the company does.

Show your learning process. A GitHub commit history showing consistent practice, a blog about what you are learning, or a portfolio of small projects all demonstrate initiative. Companies hire attitude and potential as much as they hire existing skills.`,
    tags: ['internship', 'career', 'studentlife', 'jobs'],
    readingTime: 6,
    author: 'WriteHub Team',
    status: 'published'
  },
  {
    title: 'My Notion Setup for Managing College Projects',
    category: 'Productivity',
    excerpt: 'How I use Notion to track assignments, projects, and deadlines without ever missing something important.',
    content: `I used to manage college deadlines with a mix of WhatsApp forwards, sticky notes, and memory. I missed two assignment submissions in third year before finally building a system in Notion that actually works.

The core of my setup is a single Master Tasks database. Every assignment, project, lab record, and exam gets an entry here with a title, course name, due date, status, and priority level. A filtered view called This Week shows only items due in the next seven days.

For each major project, I create a separate page linked to the task entry. Inside that page I keep the problem statement, my approach notes, useful resources, and a simple progress checklist. Having everything in one place means I never waste time hunting for information I already found once.

The weekly review is the most important part. Every Sunday I spend 20 minutes reviewing the week ahead, archiving completed tasks, and adding new ones. This single habit eliminated missed deadlines completely.

Notion is free for students and works across all devices. Start with just the task database. Do not build the perfect system on day one — build something simple that you will actually use every day.`,
    tags: ['notion', 'productivity', 'organization', 'college'],
    readingTime: 4,
    author: 'WriteHub Team',
    status: 'published'
  },
  {
    title: 'Understanding Git for the First Time — No Jargon',
    category: 'Technology',
    excerpt: 'Git explained in plain language for students who keep putting off learning it.',
    content: `Git is the one tool that every developer uses every single day, yet most programming courses barely cover it. If you have been avoiding Git because the terminology feels confusing, this explanation is for you.

Git is a tool that takes snapshots of your project at different points in time. Each snapshot is called a commit. If you break something, you can go back to any previous snapshot. If you want to try a new feature without risking your working code, you create a branch — a separate line of development.

The three most important commands are git add, git commit, and git push. Git add selects the files you want to include in your next snapshot. Git commit creates the snapshot with a message. Git push sends your commits to GitHub so they are stored online and accessible from anywhere.

GitHub is not the same as Git. Git is the tool that runs on your computer and tracks changes locally. GitHub is a website that stores your Git repositories online. Think of Git as Microsoft Word and GitHub as Google Drive.

Start with four commands: git init, git add dot, git commit with a message, and git push. You can learn everything else as you need it. These four cover most of your daily work as a developer.`,
    tags: ['git', 'github', 'versioncontrol', 'beginners'],
    readingTime: 5,
    author: 'WriteHub Team',
    status: 'published'
  },
  {
    title: 'Why Every Engineering Student Should Start a Blog',
    category: 'Student Life',
    excerpt: 'Starting a blog during your engineering years is one of the best career decisions you can make.',
    content: `When I tell engineering students they should start a blog, the most common response is that they do not know enough to write about anything. That response is exactly wrong, and it is exactly why you should start.

Writing forces you to understand things properly. You can have a vague understanding of a concept that feels like real knowledge. The moment you try to explain it clearly in writing, every gap in your understanding becomes immediately obvious.

A blog builds your professional presence years before you graduate. Recruiters and hiring managers search for candidates online. A blog that documents your learning journey — even beginner-level content — tells a powerful story about initiative and consistency.

Your early posts do not need to be expert-level. Document what you are learning this week. Explain a concept that confused you and how you finally understood it. Write the explanation you wish you had found when you were struggling.

Start small. One post per month is enough. Do not wait for permission, expertise, or a perfect platform. The habit of writing and publishing regularly will compound into something genuinely impressive by the time you graduate.`,
    tags: ['blogging', 'engineering', 'career', 'writing'],
    readingTime: 4,
    author: 'WriteHub Team',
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
    console.log('Admin user created — username: admin  |  password: admin123');

    console.log('\nSeeding complete! Now run: node app.js');
    mongoose.connection.close();
  } catch (err) {
    console.error('Seeding error:', err);
    mongoose.connection.close();
  }
}

seed();
