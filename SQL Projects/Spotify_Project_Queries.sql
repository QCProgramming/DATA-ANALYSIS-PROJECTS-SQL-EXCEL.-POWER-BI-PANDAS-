
--CREATE TABLE 


DROP TABLE IF EXISTS dataset;

CREATE TABLE dataset (
    Column1 INT,
    track_id VARCHAR(50),
    artists VARCHAR(255),
    album_name VARCHAR(255),
    track_name VARCHAR(255),
    popularity INT,
    duration_ms INT,
    explicit BOOLEAN,
    danceability DECIMAL(4,3),
    energy DECIMAL(4,3),
    `key` INT,
    loudness DECIMAL(5,3),
    mode INT,
    speechiness DECIMAL(4,3),
    acousticness DECIMAL(5,4),
    instrumentalness DECIMAL(6,5),
    liveness DECIMAL(4,3),
    valence DECIMAL(4,3),
    tempo DECIMAL(6,3),
    time_signature INT,
    track_genre VARCHAR(100)
);


-- 1.) Check how many total tracks you have (should be around 114,000)
SELECT COUNT(*) AS total_tracks FROM dataset;

-- 2.) Preview the first 5 rows to make sure columns match up
SELECT track_name, artists, album_name, popularity, track_genre 
FROM dataset 
LIMIT 5;

--3.) Find the Top 10 Most Popular Tracks

SELECT 
    track_name, 
    artists, 
    popularity, 
    track_genre 
FROM dataset 
ORDER BY popularity DESC 
LIMIT 10;


--4.) Retrieve the total number of tracks
SELECT COUNT(track_id) AS Total_Tracks
FROM spotify_data;


--5.) Find the Most Popular Music Genres
Which genres have the highest average popularity across all their songs?
SELECT 
    track_genre, 
    ROUND(AVG(popularity), 2) AS avg_popularity,
    COUNT(*) AS song_count
FROM dataset
GROUP BY track_genre
ORDER BY avg_popularity DESC
LIMIT 10;

--6.) Find High-Energy, High-Danceability Songs

SELECT 
    track_name, 
    artists, 
    danceability, 
    energy, 
    tempo
FROM dataset
WHERE danceability > 0.8 AND energy > 0.8
ORDER BY popularity DESC
LIMIT 15;