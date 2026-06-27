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
const Contact = require('./models/Contact');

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

// ── USER ROUTES ───────────────────────────────────────────────────────────────

app.get('/', async (req, res) => {
  try {
    const { category, page = 1 } = req.query;
    const limit  = 6;
    const skip   = (page - 1) * limit;
    const filter = { status: 'published' };
    if (category) filter.category = category;

    const posts      = await Post.find(filter).sort({ createdAt: -1 }).skip(skip).limit(limit);
    const total      = await Post.countDocuments(filter);
    const totalPages = Math.ceil(total / limit);
    const categories = ['Technology', 'Productivity', 'Student Life', 'Books & Learning', 'Project Showcase'];

    res.render('user/home', {
      posts,
      categories,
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
app.get('/podcast', (req, res) => res.render('user/podcast'));

app.get('/contact', (req, res) => res.render('user/contact', { success: false }));

app.post('/contact', async (req, res) => {
  try {
    const { name, email, subject, message } = req.body;
    if (name && email && message) {
      await Contact.create({
        name:    name.trim(),
        email:   email.trim(),
        subject: subject ? subject.trim() : 'No subject',
        message: message.trim()
      });
    }
    res.render('user/contact', { success: true });
  } catch (err) {
    res.render('user/contact', { success: false });
  }
});

// ── ADMIN ROUTES ──────────────────────────────────────────────────────────────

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
    const posts           = await Post.find().sort({ createdAt: -1 });
    const totalComments   = await Comment.countDocuments();
    const totalMessages   = await Contact.countDocuments();
    res.render('admin/dashboard', {
      posts,
      totalPosts:     posts.length,
      publishedPosts: posts.filter(p => p.status === 'published').length,
      draftPosts:     posts.filter(p => p.status === 'draft').length,
      totalComments,
      totalMessages
    });
  } catch (err) {
    res.status(500).send('Server Error');
  }
});

app.get('/messages', isAdmin, async (req, res) => {
  try {
    const messages = await Contact.find().sort({ createdAt: -1 });
    res.render('admin/messages', { messages });
  } catch (err) {
    res.status(500).send('Server Error');
  }
});

app.post('/messages/delete/:id', isAdmin, async (req, res) => {
  try {
    await Contact.findByIdAndDelete(req.params.id);
    res.redirect('/messages');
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
      author:      'WriteHub Team'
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

app.use((req, res) => {
  res.status(404).send('<h1 style="font-family:sans-serif;text-align:center;margin-top:100px">404 — Page Not Found</h1><p style="text-align:center"><a href="/">Go Home</a></p>');
});

const PORT = process.env.PORT || 3000;
app.listen(PORT, () => console.log(`WriteHub running at http://localhost:${PORT}`));
