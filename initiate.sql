CREATE TABLE server_users (
    discord_user_id VARCHAR(50),
    discord_server_id VARCHAR(50),
    classification VARCHAR(50),
    age_if_true VARCHAR(50),
    role_added TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    role_deleted TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE server_user_roles (
    discord_user_id VARCHAR(50),
    discord_role_id VARCHAR(50),
    role_name VARCHAR(50)
);

INSERT INTO server_users (discord_user_id, discord_server_id, classification, age_if_true, role_added, role_deleted)
VALUES
(1001, 2001, 'role1', 21, '2025-01-01', NULL),
(1002, 2001, 'role2', 19, '2025-02-01', '2025-05-01'),
(1003, 2001, 'role3', 25, '2025-03-01', NULL),
(1004, 2001, 'role4', 15, '2025-01-15', NULL),
(1005, 2001, 'role5', 30, '2025-04-10', NULL);

INSERT INTO server_user_roles (discord_user_id, discord_role_id, role_name)
VALUES
-- Gender roles
(1001, 5001, 'Male'),
(1002, 5002, 'Female'),
(1003, 5001, 'Male'),
(1004, 5002, 'Female'),
(1005, 5001, 'Male'),

-- Location roles
(1001, 6001, 'USA'),
(1002, 6002, 'Canada'),
(1003, 6001, 'USA'),
(1004, 6003, 'UK'),

-- Age roles
(1001, 7001, '21+'),
(1002, 7002, '18-20'),
(1003, 7003, '25+'),
(1004, 7004, 'Under 18'),
(1005, 7005, '30+');

CREATE TABLE role_estimated_user_data (
    discord_user_id VARCHAR(50),
    gender VARCHAR(50),
    location VARCHAR(50),
    age VARCHAR(50),
    gender_role_id VARCHAR(50),
    location_role_id VARCHAR(50),
    age_role_id VARCHAR(50)
);

INSERT INTO role_estimated_user_data (
    discord_user_id, gender, location, age,
    gender_role_id, location_role_id, age_role_id
)
SELECT
    u.discord_user_id,
    g.role_name AS gender,
    l.role_name AS location,
    a.role_name AS age,
    g.discord_role_id AS gender_role_id,
    l.discord_role_id AS location_role_id,
    a.discord_role_id AS age_role_id
FROM server_users u
JOIN server_user_roles g ON u.discord_user_id = g.discord_user_id
   AND g.role_name IN ('Male', 'Female')
JOIN server_user_roles l ON u.discord_user_id = l.discord_user_id
   AND l.role_name IN ('USA', 'Canada', 'UK')
JOIN server_user_roles a ON u.discord_user_id = a.discord_user_id
   AND a.role_name IN ('21+', '18-20', '25+', 'Under 18', '30+')