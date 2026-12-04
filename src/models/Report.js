const mongoose = require('mongoose');

const flagSchema = new mongoose.Schema(
  {
    title: String,
    severity: { type: String, enum: ['LOW', 'MEDIUM', 'HIGH'] },
    confidence: { type: String, enum: ['LOW', 'MEDIUM', 'HIGH'] },
    evidence: String,
  },
  { _id: false }
);

const reportSchema = new mongoose.Schema(
  {
    userId: { type: mongoose.Schema.Types.ObjectId, ref: 'User', required: true, index: true },
    status: { type: String, enum: ['PROCESSING', 'DONE', 'FAILED'], default: 'PROCESSING' },
    progress: { type: Number, default: 0 },
    fields: {
      make: String, model: String, year: Number, mileage: Number, city: String,
      fuel: String, transmission: String, engineCc: Number, price: Number,
    },
    verdict: { type: String, enum: ['GOOD_DEAL', 'FAIR', 'OVERPRICED', 'SUSPICIOUS'] },
    priceRange: { low: Number, high: Number },
    confidence: { type: String, enum: ['LOW', 'MEDIUM', 'HIGH'] },
    flags: [flagSchema],
    checklist: [{ item: String, group: String, done: { type: Boolean, default: false } }],
    sellerQuestions: [String],
    drafts: { en: String, romanUrdu: String },
    negotiation: { target: Number, walkAway: Number, script: String },
    findings: [{ type: { type: String }, text: String, confidence: String }],
  },
  { timestamps: true }
);

module.exports = mongoose.model('Report', reportSchema);
