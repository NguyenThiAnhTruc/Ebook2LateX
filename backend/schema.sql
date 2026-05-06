-- PostgreSQL schema for Ebook2LateX

CREATE TABLE IF NOT EXISTS documents (
    id BIGSERIAL PRIMARY KEY,
    file_name TEXT NOT NULL,
    file_path TEXT NOT NULL,
    upload_date TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    status TEXT NOT NULL DEFAULT 'pending'
);

CREATE TABLE IF NOT EXISTS formula_entries (
    id BIGSERIAL PRIMARY KEY,
    document_id BIGINT NOT NULL REFERENCES documents(id) ON DELETE CASCADE,
    raw_image_path TEXT,
    latex_content TEXT NOT NULL,
    order_index INTEGER NOT NULL DEFAULT 0,
    created_at TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    updated_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS users (
    user_id BIGSERIAL PRIMARY KEY,
    username TEXT UNIQUE,
    email TEXT UNIQUE,
    password_hash TEXT NOT NULL,
    full_name TEXT,
    role TEXT NOT NULL DEFAULT 'viewer',
    last_login TIMESTAMPTZ,
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    CONSTRAINT users_username_or_email_chk CHECK (username IS NOT NULL OR email IS NOT NULL)
);

CREATE TABLE IF NOT EXISTS logs (
    log_id BIGSERIAL PRIMARY KEY,
    formula_id BIGINT REFERENCES formula_entries(id) ON DELETE SET NULL,
    processing_time_ms INTEGER,
    confidence_score NUMERIC(5,4),
    error_type TEXT,
    error_message TEXT,
    log_timestamp TIMESTAMPTZ NOT NULL DEFAULT NOW(),
    environment_info TEXT
);

CREATE INDEX IF NOT EXISTS idx_formula_entries_document_id ON formula_entries(document_id);
CREATE INDEX IF NOT EXISTS idx_logs_formula_id ON logs(formula_id);
