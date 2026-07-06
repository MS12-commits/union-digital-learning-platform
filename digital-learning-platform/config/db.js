const mysql = require('mysql2/promise');
const { Pool } = require('pg');
const dotenv = require('dotenv');

dotenv.config();

const dbType = process.env.DB_TYPE || 'mysql';

let db;

if (dbType === 'mysql') {
  db = mysql.createPool({
    host: process.env.MYSQL_HOST,
    user: process.env.MYSQL_USER,
    password: process.env.MYSQL_PASSWORD,
    database: process.env.MYSQL_DATABASE,
    waitForConnections: true,
    connectionLimit: 10,
    queueLimit: 0
  });
} else if (dbType === 'postgresql') {
  db = new Pool({
    host: process.env.PG_HOST,
    user: process.env.PG_USER,
    password: process.env.PG_PASSWORD,
    database: process.env.PG_DATABASE,
  });
} else {
  throw new Error('Unsupported DB_TYPE');
}

module.exports = db;