-- Test Data for Hajj/Umrah Assistant
-- Run this after initializing the database to populate with test data

-- Insert test agency
INSERT INTO agencies (id, name, contact_person, phone, email, password_hash, created_at)
VALUES (
    'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11',
    'Test Hajj Agency',
    'Mohammed Ali',
    '+966501234567',
    'test@hajjagency.com',
    '$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyYqJ5q5q5q5', -- password: testpass123
    NOW()
);

-- Insert test tents
INSERT INTO tents (id, block, tent_number, gps_lat, gps_lng, agency_id, created_at)
VALUES
    ('b1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'A', '101', 21.4225, 39.8261, 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', NOW()),
    ('b2eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'A', '102', 21.4226, 39.8262, 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', NOW()),
    ('b3eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'B', '201', 21.4227, 39.8263, 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', NOW());

-- Insert test hotels
INSERT INTO hotels (id, name, gps_lat, gps_lng, floor, room, agency_id, created_at)
VALUES
    ('c1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Grand Makkah Hotel', 21.4225, 39.8262, 5, '501', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', NOW()),
    ('c2eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Al Haram Hotel', 21.4226, 39.8263, 10, '1001', 'a0eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', NOW());

-- Insert test pilgrims
INSERT INTO pilgrims (id, name, phone, language, tent_id, hotel_id, created_at)
VALUES
    ('d1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Ahmed Rahman', '+8801712345678', 'bn', 'b1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'c1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', NOW()),
    ('d2eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Fatima Begum', '+8801712345679', 'bn', 'b2eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'c1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', NOW()),
    ('d3eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Mohammed Ali', '+8801712345680', 'en', 'b3eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'c2eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', NOW());

-- Insert test heat alerts
INSERT INTO heat_alerts (id, temperature, heat_index, level, timestamp)
VALUES
    ('e1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 42.0, 48.0, 'level_2', NOW() - INTERVAL '1 hour'),
    ('e2eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 45.0, 52.0, 'danger', NOW() - INTERVAL '30 minutes');

-- Insert test crowd zones
INSERT INTO crowd_zones (id, zone_name, density_score, gps_lat, gps_lng, timestamp)
VALUES
    ('f1eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Jamarat', 0.75, 21.4225, 39.8261, NOW() - INTERVAL '15 minutes'),
    ('f2eebc99-9c0b-4ef8-bb6d-6bb9bd380a11', 'Tawaf', 0.65, 21.4225, 39.8262, NOW() - INTERVAL '10 minutes');

-- Display inserted data
SELECT 'Agencies:' as info;
SELECT id, name, email FROM agencies;

SELECT 'Tents:' as info;
SELECT id, block, tent_number FROM tents;

SELECT 'Hotels:' as info;
SELECT id, name, floor, room FROM hotels;

SELECT 'Pilgrims:' as info;
SELECT id, name, phone, language FROM pilgrims;

