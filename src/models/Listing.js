const mongoose = require('mongoose');
// Training / comparable records (public datasets + manually collected). No scraping.
module.exports = mongoose.model(
  'Listing',
  new mongoose.Schema(
    {
      make: String, model: String, year: Number, mileage: Number,
      city: String, price: Number, sourceNote: String,
    },
    { timestamps: true }
  )
);
