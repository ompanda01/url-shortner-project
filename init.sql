CREATE TABLE url (
    id               INT   AUTO_INCREMENT   PRIMARY KEY,
    original_url     VARCHAR(2000)            NOT NULL , 
    short_url        VARCHAR(100) UNIQUE            NOT NULL , 
    clicks           INT         DEFAULT 0    NOT NULL , 
    created          TIMESTAMP   DEFAULT CURRENT_TIMESTAMP    NOT NULL

);

INSERT INTO url (original_url , short_url) VALUES

    ('https://www.google.com' , 'google1'),
    ('https://github.com' , 'github1');
