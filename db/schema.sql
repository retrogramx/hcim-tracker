-- HCIM Tracker Database Schema
-- SQLite3 database for tracking OSRS HCIM guide progress
-- Enable foreign key support (SQLite requires this)
PRAGMA foreign_keys = ON;

-- ============================================================
-- Table: episodes
-- Purpose: Top-level organization (Episode 1, Episode 2, etc.)
-- ============================================================
CREATE TABLE
    IF NOT EXISTS episodes (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT UNIQUE NOT NULL
    );

-- ============================================================
-- Table: banks
-- Purpose: Sub-sections within episodes (Bank 1, Bank 2, etc.)
-- Relationship: Many banks belong to one episode
-- ============================================================
CREATE TABLE
    IF NOT EXISTS banks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        episode_id INTEGER NOT NULL,
        number INTEGER NOT NULL,
        -- Ensure each episode has unique bank numbers
        UNIQUE (episode_id, number),
        -- Foreign key with cascade delete
        FOREIGN KEY (episode_id) REFERENCES episodes (id) ON DELETE CASCADE
    );

-- ============================================================
-- Table: steps
-- Purpose: Individual tasks/actions to complete
-- Relationship: Many steps belong to one bank
-- ============================================================
CREATE TABLE
    IF NOT EXISTS steps (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        bank_id INTEGER NOT NULL,
        title TEXT NOT NULL,
        -- Optional metadata
        quests TEXT, -- Quest names (comma-separated)
        items_to_keep TEXT, -- Items to bank/keep
        skill_target_xp INTEGER, -- XP goal for skills
        area TEXT, -- Geographic location
        -- Status tracking
        status TEXT NOT NULL DEFAULT 'not_started', -- Enum: not_started, in_progress, done
        -- Timestamps (ISO 8601 format, UTC)
        created_at TEXT NOT NULL DEFAULT (datetime ('now', 'utc')),
        completed_at TEXT, -- NULL until marked done
        -- User notes
        notes TEXT, -- Freeform notes
        -- Foreign key with cascade delete
        FOREIGN KEY (bank_id) REFERENCES banks (id) ON DELETE CASCADE,
        -- Ensure status is valid
        CHECK (status IN ('not_started', 'in_progress', 'done'))
    );

-- ============================================================
-- Table: settings
-- Purpose: Application configuration (key-value store)
-- ============================================================
CREATE TABLE
    IF NOT EXISTS settings (name TEXT PRIMARY KEY, value TEXT);

-- ============================================================
-- Indexes for performance
-- Purpose: Speed up common queries
-- ============================================================
CREATE INDEX IF NOT EXISTS idx_steps_bank_id ON steps (bank_id);

CREATE INDEX IF NOT EXISTS idx_steps_status ON steps (status);

CREATE INDEX IF NOT EXISTS idx_steps_completed_at ON steps (completed_at);

CREATE INDEX IF NOT EXISTS idx_banks_episode_id ON banks (episode_id);