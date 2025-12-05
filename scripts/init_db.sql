-- PostgreSQL Database Schema for Hajj/Umrah Assistant
-- Run this script to create the database and tables

-- Create database (run as superuser)
-- CREATE DATABASE hajj_umrah_db;

-- Connect to database
-- \c hajj_umrah_db;

-- Create extensions
CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

-- Create tables (these will be created by SQLAlchemy, but here's the SQL for reference)

-- Agencies table
CREATE TABLE IF NOT EXISTS agencies (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(255) NOT NULL,
    contact_person VARCHAR(255) NOT NULL,
    phone VARCHAR(20) NOT NULL UNIQUE,
    email VARCHAR(255) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Tents table
CREATE TABLE IF NOT EXISTS tents (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    block VARCHAR(50) NOT NULL,
    tent_number VARCHAR(50) NOT NULL,
    gps_lat FLOAT NOT NULL,
    gps_lng FLOAT NOT NULL,
    agency_id UUID NOT NULL REFERENCES agencies(id) ON DELETE CASCADE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Hotels table
CREATE TABLE IF NOT EXISTS hotels (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(255) NOT NULL,
    gps_lat FLOAT NOT NULL,
    gps_lng FLOAT NOT NULL,
    floor INTEGER,
    room VARCHAR(50),
    agency_id UUID NOT NULL REFERENCES agencies(id) ON DELETE CASCADE,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Pilgrims table
CREATE TABLE IF NOT EXISTS pilgrims (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    name VARCHAR(255) NOT NULL,
    phone VARCHAR(20) NOT NULL UNIQUE,
    language VARCHAR(10) DEFAULT 'bn' NOT NULL,
    tent_id UUID REFERENCES tents(id),
    hotel_id UUID REFERENCES hotels(id),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Heat alerts table
CREATE TABLE IF NOT EXISTS heat_alerts (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    temperature FLOAT NOT NULL,
    heat_index FLOAT NOT NULL,
    level VARCHAR(20) NOT NULL,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Crowd zones table
CREATE TABLE IF NOT EXISTS crowd_zones (
    id UUID PRIMARY KEY DEFAULT uuid_generate_v4(),
    zone_name VARCHAR(100) NOT NULL,
    density_score FLOAT NOT NULL,
    gps_lat FLOAT,
    gps_lng FLOAT,
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Create indexes
CREATE INDEX IF NOT EXISTS idx_pilgrims_phone ON pilgrims(phone);
CREATE INDEX IF NOT EXISTS idx_pilgrims_tent_id ON pilgrims(tent_id);
CREATE INDEX IF NOT EXISTS idx_pilgrims_hotel_id ON pilgrims(hotel_id);
CREATE INDEX IF NOT EXISTS idx_tents_agency_id ON tents(agency_id);
CREATE INDEX IF NOT EXISTS idx_hotels_agency_id ON hotels(agency_id);
CREATE INDEX IF NOT EXISTS idx_heat_alerts_timestamp ON heat_alerts(timestamp);
CREATE INDEX IF NOT EXISTS idx_crowd_zones_timestamp ON crowd_zones(timestamp);

