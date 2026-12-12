const express = require('express');
const axios = require('axios');
const public_users = express.Router();

const API_BASE_URL = process.env.BOOK_API_URL || 'http://localhost:5000';

// Task 10: Get all books available in the shop using async/await with Axios
public_users.get('/', async function (req, res) {
  try {
    const response = await axios.get(`${API_BASE_URL}/books`);
    return res.status(200).json(response.data);
  } catch (error) {
    return res.status(500).json({ message: 'Error retrieving books', error: error.message });
  }
});

// Task 11: Get book details based on ISBN using Promise callbacks with Axios
public_users.get('/isbn/:isbn', function (req, res) {
  const { isbn } = req.params;

  axios
    .get(`${API_BASE_URL}/books/isbn/${encodeURIComponent(isbn)}`)
    .then((response) => {
      return res.status(200).json(response.data);
    })
    .catch((error) => {
      const status = error.response ? error.response.status : 500;
      return res.status(status).json({ message: 'Error fetching book by ISBN', error: error.message });
    });
});

// Task 12: Get book details based on author using async/await with Axios
public_users.get('/author/:author', async function (req, res) {
  const { author } = req.params;

  try {
    const response = await axios.get(`${API_BASE_URL}/books/author/${encodeURIComponent(author)}`);
    return res.status(200).json(response.data);
  } catch (error) {
    const status = error.response ? error.response.status : 500;
    return res.status(status).json({ message: 'Error fetching books by author', error: error.message });
  }
});

// Task 13: Get all books based on title using async/await with Axios
public_users.get('/title/:title', async function (req, res) {
  const { title } = req.params;

  try {
    const response = await axios.get(`${API_BASE_URL}/books/title/${encodeURIComponent(title)}`);
    return res.status(200).json(response.data);
  } catch (error) {
    const status = error.response ? error.response.status : 500;
    return res.status(status).json({ message: 'Error fetching books by title', error: error.message });
  }
});

module.exports.general = public_users;
