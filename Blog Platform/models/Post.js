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
  author:      { type: String, default: 'WriteHub Team' }
}, { timestamps: true });

module.exports = mongoose.model('Post', postSchema);
