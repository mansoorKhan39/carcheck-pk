function notFound(req, res) {
  res.status(404).json({ error: 'NOT_FOUND' });
}

// eslint-disable-next-line no-unused-vars
function errorHandler(err, req, res, next) {
  console.error(err);
  if (err.name === 'ZodError') {
    return res.status(400).json({ error: 'VALIDATION_ERROR', details: err.errors });
  }
  res.status(err.status || 500).json({ error: err.code || 'SERVER_ERROR' });
}

module.exports = { notFound, errorHandler };
