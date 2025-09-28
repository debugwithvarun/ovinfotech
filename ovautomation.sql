-- phpMyAdmin SQL Dump
-- version 5.2.1
-- https://www.phpmyadmin.net/
--
-- Host: 127.0.0.1
-- Generation Time: Mar 13, 2025 at 05:38 PM
-- Server version: 10.4.32-MariaDB
-- PHP Version: 8.2.12

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";


/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!40101 SET NAMES utf8mb4 */;

--
-- Database: `ovautomation`
--

-- --------------------------------------------------------

--
-- Table structure for table `device`
--

CREATE TABLE `device` (
  `sno` int(11) NOT NULL,
  `devicename` varchar(50) NOT NULL,
  `api` varchar(400) NOT NULL,
  `logopath` varchar(150) NOT NULL,
  `email` varchar(80) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `device`
--

INSERT INTO `device` (`sno`, `devicename`, `api`, `logopath`, `email`) VALUES
(1, 'storeroom', '3010400', 'device//3010400storeroom.jpeg', 'vc28022004@gmail.com');

-- --------------------------------------------------------

--
-- Table structure for table `port`
--

CREATE TABLE `port` (
  `sno` int(11) NOT NULL,
  `devicename` varchar(50) NOT NULL,
  `email` varchar(80) NOT NULL,
  `api` varchar(500) NOT NULL,
  `portno` int(30) NOT NULL,
  `portname` varchar(150) NOT NULL,
  `porttype` varchar(150) NOT NULL,
  `portvalue` varchar(10) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `port`
--

INSERT INTO `port` (`sno`, `devicename`, `email`, `api`, `portno`, `portname`, `porttype`, `portvalue`) VALUES
(1, 'storeroom', 'vc28022004@gmail.com', '3010400', 23, 'fan', 'portlogo/fan.png', '0'),
(7, 'storeroom', 'vc28022004@gmail.com', '3010400', 22, 'ac', 'portlogo/ac.png', '0'),
(8, 'storeroom', 'vc28022004@gmail.com', '3010400', 21, 'cooler', 'portlogo/cooler.png', '0');

-- --------------------------------------------------------

--
-- Table structure for table `users`
--

CREATE TABLE `users` (
  `sno` int(11) NOT NULL,
  `name` varchar(50) NOT NULL,
  `email` varchar(80) NOT NULL,
  `password` varchar(50) NOT NULL,
  `dob` date NOT NULL,
  `logo` varchar(150) DEFAULT NULL,
  `verify` int(11) DEFAULT 0
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data for table `users`
--

INSERT INTO `users` (`sno`, `name`, `email`, `password`, `dob`, `logo`, `verify`) VALUES
(1, 'admin', 'vc28022004@gmail.com', 'Varun@143', '2004-02-28', 'profile//vc28022004@gmail.com.jpeg', 1),
(13, 'unender pal', 'palunendra017@gmail.com', 'varunbeta', '2004-06-07', 'profile//palunendra017@gmail.com.jpeg', 0);

--
-- Indexes for dumped tables
--

--
-- Indexes for table `device`
--
ALTER TABLE `device`
  ADD PRIMARY KEY (`sno`);

--
-- Indexes for table `port`
--
ALTER TABLE `port`
  ADD PRIMARY KEY (`sno`);

--
-- Indexes for table `users`
--
ALTER TABLE `users`
  ADD PRIMARY KEY (`sno`);

--
-- AUTO_INCREMENT for dumped tables
--

--
-- AUTO_INCREMENT for table `device`
--
ALTER TABLE `device`
  MODIFY `sno` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=5;

--
-- AUTO_INCREMENT for table `port`
--
ALTER TABLE `port`
  MODIFY `sno` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=9;

--
-- AUTO_INCREMENT for table `users`
--
ALTER TABLE `users`
  MODIFY `sno` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=14;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
