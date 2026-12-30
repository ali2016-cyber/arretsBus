CREATE DATABASE IF NOT EXISTS BusOpti;
USE BusOpti;

CREATE TABLE ETABLISSEMENT (
    id INT PRIMARY KEY AUTO_INCREMENT,
    nom VARCHAR(50),
    email VARCHAR(50) UNIQUE,
    motDePass VARCHAR(255), 
    NombrArrets INT, 
    NombrPerson INT,
    personCSV MEDIUMTEXT
    );

CREATE TABLE ARRET (
    id INT PRIMARY KEY AUTO_INCREMENT,
    etablissementID INT,
    position VARCHAR(20),
    FOREIGN KEY (etablissementID) REFERENCES ETABLISSEMENT(id)
);

CREATE TABLE PERSONNEL (
    nom VARCHAR(30),
    email VARCHAR(30) UNIQUE,
    motDePass VARCHAR(255), 
    postion VARCHAR(20),
    arretID INT,
    docID VARCHAR(120),
    etablissementID INT,
    FOREIGN KEY (arretID) REFERENCES ARRET(id),
    FOREIGN KEY (etablissementID) REFERENCES ETABLISSEMENT(id)
);

CREATE TABLE usrSessions (
    id VARCHAR(50)
);