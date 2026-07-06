const db = require('../config/db');

class User {
  static async create({ name, email, password, role }) {
    const hashedPassword = require('bcryptjs').hashSync(password, 10);
    let query, params;

    if (process.env.DB_TYPE === 'mysql') {
      query = 'INSERT INTO users (name, email, password, role) VALUES (?, ?, ?, ?)';
      params = [name, email, hashedPassword, role];
    } else {
      query = 'INSERT INTO users (name, email, password, role) VALUES ($1, $2, $3, $4) RETURNING id';
      params = [name, email, hashedPassword, role];
    }

    const [result] = await db.query(query, params);
    return result;
  }

  static async findByEmail(email) {
    let query;
    if (process.env.DB_TYPE === 'mysql') {
      query = 'SELECT * FROM users WHERE email = ?';
    } else {
      query = 'SELECT * FROM users WHERE email = $1';
    }
    const [rows] = await db.query(query, [email]);
    return rows[0];
  }

  // Add more methods as needed
}

module.exports = User;