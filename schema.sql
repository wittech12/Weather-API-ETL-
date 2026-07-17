-- Create destination table with explicit types and a composite primary key
CREATE TABLE IF NOT EXISTS user_session_logs (
    user_id UUID NOT NULL,
    session_id VARCHAR(100) NOT NULL,
    login_timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    ip_address VARCHAR(45) NOT NULL,
    device_type VARCHAR(50),
    is_active BOOLEAN DEFAULT TRUE,
    -- Composite primary key ensures a user cannot have duplicate identical session IDs
    PRIMARY KEY (user_id, session_id)
);