PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS users (
  id INTEGER PRIMARY KEY,
  username TEXT NOT NULL UNIQUE,
  email TEXT NOT NULL UNIQUE,
  password TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS loan (
  loan_id INTEGER PRIMARY KEY,
  lender_id INTEGER NOT NULL,
  borrower_id INTEGER NOT NULL,
  asset_id INTEGER NOT NULL,
  amount DECIMAL(10,2) NOT NULL,
  interest_rate DECIMAL(10,2) NOT NULL,
  term INTEGER NOT NULL,
  status TEXT NOT NULL,
  FOREIGN KEY (lender_id) REFERENCES users (id),
  FOREIGN KEY (borrower_id) REFERENCES users (id),
  FOREIGN KEY (asset_id) REFERENCES asset (id)
);

CREATE TABLE IF NOT EXISTS borrow (
  borrow_id INTEGER PRIMARY KEY,
  borrower_id INTEGER NOT NULL,
  lender_id INTEGER NOT NULL,
  asset_id INTEGER NOT NULL,
  amount DECIMAL(10,2) NOT NULL,
  interest_rate DECIMAL(10,2) NOT NULL,
  term INTEGER NOT NULL,
  status TEXT NOT NULL,
  FOREIGN KEY (borrower_id) REFERENCES users (id),
  FOREIGN KEY (lender_id) REFERENCES users (id),
  FOREIGN KEY (asset_id) REFERENCES asset (id)
);

CREATE TABLE IF NOT EXISTS asset (
  id INTEGER PRIMARY KEY,
  name TEXT NOT NULL,
  value DECIMAL(10,2) NOT NULL
);