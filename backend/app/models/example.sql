-- SQL schema snippet (run with migrations)
CREATE TABLE tenants (
    id TEXT PRIMARY KEY,
    name TEXT NOT NULL,
    plan TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT now()
);
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    tenant_id TEXT REFERENCES tenants(id),
    email TEXT UNIQUE,
    password_hash TEXT,
    role TEXT
);
CREATE TABLE leads (
    id SERIAL PRIMARY KEY,
    tenant_id TEXT,
    name TEXT,
    phone TEXT,
    email TEXT,
    source TEXT,
    created_at TIMESTAMP DEFAULT now()
);
