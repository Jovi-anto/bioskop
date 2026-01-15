

SET SQL_MODE = "NO_AUTO_VALUE_ON_ZERO";
START TRANSACTION;
SET time_zone = "+00:00";



CREATE TABLE `bookings` (
  `id` int(11) NOT NULL,
  `showtime_id` int(11) DEFAULT NULL,
  `user_id` int(11) DEFAULT NULL,
  `seats_booked` text NOT NULL,
  `booking_time` datetime DEFAULT current_timestamp(),
  `total_price` decimal(10,2) NOT NULL,
  `status` enum('pending','confirmed','cancelled') DEFAULT 'pending'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `bookings`
--

INSERT INTO `bookings` (`id`, `showtime_id`, `user_id`, `seats_booked`, `booking_time`, `total_price`, `status`) VALUES
(1, 1, 1, '[\"E3\"]', '2025-11-14 05:29:38', 50.00, 'confirmed');


CREATE TABLE `cinemas` (
  `id` int(11) NOT NULL,
  `name` varchar(255) NOT NULL,
  `location` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `cinemas`
--

INSERT INTO `cinemas` (`id`, `name`, `location`) VALUES
(1, 'Jovi Cinema', 'Bandung'),
(2, 'Jovi Cinema', 'Bandung');

-- --------------------------------------------------------

--
-- Struktur dari tabel `movies`
--

CREATE TABLE `movies` (
  `id` int(11) NOT NULL,
  `title` varchar(255) NOT NULL,
  `genre` varchar(100) DEFAULT NULL,
  `duration` int(11) DEFAULT NULL,
  `synopsis` text DEFAULT NULL,
  `poster_url` varchar(255) DEFAULT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `movies`
--

INSERT INTO `movies` (`id`, `title`, `genre`, `duration`, `synopsis`, `poster_url`) VALUES
(1, 'Dilan 1990', 'Romance', 117, 'Dilan 1990 bercerita tentang kisah cinta remaja antara Dilan (Iqbaal Ramadan) dan Milea (Vanesha Prescilla) yang terjadi di Bandung. Cerita dimulai ketika Milea, yang baru menjadi mudird baru, bertemu dengan Dilan, seorang pemuda yang percaya diri dan mengaku sebagai panglima tempur geng motor. Dilan meramal bahwa suatu hari Milea akannaik motor bersamanya dan menjadi pacarnya. Film in merupakan adaptasi dari novel populer karya Pidi Baiq dan menggambarkan perjalanan cinta remaja yang penuh kejutan dan romansa.', 'https://th.bing.com/th/id/OIP.KR0jvEPdYTE1tPeP65ZyyAHaKz?w=115&h=180&c=7&r=0&o=7&cb=ucfimg2&dpr=1.5&pid=1.7&rm=3&ucfimg=1'),
(3, 'Artemis Fowl', 'Fantasy', 110, 'Nonton sendiri', 'https://www.gamersdecide.com/sites/default/files/authors/u152622/top-25-best-fantasy-movies-2020-14.jpg'),
(5, 'Mayday', 'Action', 120, 'nontooon', 'https://th.bing.com/th/id/OIP.bg7FJP49lmis70LB7pGYxwHaKF?w=202&h=275&c=7&r=0&o=7&cb=ucfimg2&dpr=1.5&pid=1.7&rm=3&ucfimg=1'),
(6, 'Waktu Maghrib', 'Horor', 110, 'uuu mengerikannn, mata dia merah sagarrr', 'https://th.bing.com/th/id/OIP.6aCVuvFiaST-_P413BfXvQHaLG?w=202&h=303&c=7&r=0&o=7&cb=ucfimg2&dpr=1.5&pid=1.7&rm=3&ucfimg=1');

-- --------------------------------------------------------

--
-- Struktur dari tabel `showtimes`
--

CREATE TABLE `showtimes` (
  `id` int(11) NOT NULL,
  `movie_id` int(11) DEFAULT NULL,
  `studio_id` int(11) DEFAULT NULL,
  `start_time` datetime NOT NULL,
  `ticket_price` decimal(10,2) NOT NULL
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `showtimes`
--

INSERT INTO `showtimes` (`id`, `movie_id`, `studio_id`, `start_time`, `ticket_price`) VALUES
(1, 1, 1, '2014-01-19 19:00:00', 50.00),
(3, 3, 2, '2025-02-13 14:00:00', 50.00),
(5, 5, 2, '2025-11-02 12:30:00', 60.00),
(6, 6, 1, '2025-05-16 17:30:00', 45.00);

-- --------------------------------------------------------

--
-- Struktur dari tabel `studios`
--

CREATE TABLE `studios` (
  `id` int(11) NOT NULL,
  `cinema_id` int(11) DEFAULT NULL,
  `name` varchar(255) NOT NULL,
  `seat_layout` longtext CHARACTER SET utf8mb4 COLLATE utf8mb4_bin DEFAULT NULL CHECK (json_valid(`seat_layout`))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

--
-- Dumping data untuk tabel `studios`
--

INSERT INTO `studios` (`id`, `cinema_id`, `name`, `seat_layout`) VALUES
(1, NULL, 'Studio 1', NULL),
(2, NULL, 'Studio 2', NULL);

--
-- Indexes for dumped tables
--

--
-- Indeks untuk tabel `bookings`
--
ALTER TABLE `bookings`
  ADD PRIMARY KEY (`id`),
  ADD KEY `showtime_id` (`showtime_id`);

--
-- Indeks untuk tabel `cinemas`
--
ALTER TABLE `cinemas`
  ADD PRIMARY KEY (`id`);

--
-- Indeks untuk tabel `movies`
--
ALTER TABLE `movies`
  ADD PRIMARY KEY (`id`);

--
-- Indeks untuk tabel `showtimes`
--
ALTER TABLE `showtimes`
  ADD PRIMARY KEY (`id`),
  ADD KEY `movie_id` (`movie_id`),
  ADD KEY `studio_id` (`studio_id`);

--
-- Indeks untuk tabel `studios`
--
ALTER TABLE `studios`
  ADD PRIMARY KEY (`id`),
  ADD KEY `cinema_id` (`cinema_id`);

--
-- AUTO_INCREMENT untuk tabel yang dibuang
--

--
-- AUTO_INCREMENT untuk tabel `bookings`
--
ALTER TABLE `bookings`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT untuk tabel `cinemas`
--
ALTER TABLE `cinemas`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- AUTO_INCREMENT untuk tabel `movies`
--
ALTER TABLE `movies`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT untuk tabel `showtimes`
--
ALTER TABLE `showtimes`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=7;

--
-- AUTO_INCREMENT untuk tabel `studios`
--
ALTER TABLE `studios`
  MODIFY `id` int(11) NOT NULL AUTO_INCREMENT, AUTO_INCREMENT=3;

--
-- Ketidakleluasaan untuk tabel pelimpahan (Dumped Tables)
--

--
-- Ketidakleluasaan untuk tabel `bookings`
--
ALTER TABLE `bookings`
  ADD CONSTRAINT `bookings_ibfk_1` FOREIGN KEY (`showtime_id`) REFERENCES `showtimes` (`id`) ON DELETE CASCADE;

--
-- Ketidakleluasaan untuk tabel `showtimes`
--
ALTER TABLE `showtimes`
  ADD CONSTRAINT `showtimes_ibfk_1` FOREIGN KEY (`movie_id`) REFERENCES `movies` (`id`) ON DELETE CASCADE,
  ADD CONSTRAINT `showtimes_ibfk_2` FOREIGN KEY (`studio_id`) REFERENCES `studios` (`id`) ON DELETE CASCADE;

--
-- Ketidakleluasaan untuk tabel `studios`
--
ALTER TABLE `studios`
  ADD CONSTRAINT `studios_ibfk_1` FOREIGN KEY (`cinema_id`) REFERENCES `cinemas` (`id`) ON DELETE CASCADE;
COMMIT;

/*!40101 SET CHARACTER_SET_CLIENT=@OLD_CHARACTER_SET_CLIENT */;
/*!40101 SET CHARACTER_SET_RESULTS=@OLD_CHARACTER_SET_RESULTS */;
/*!40101 SET COLLATION_CONNECTION=@OLD_COLLATION_CONNECTION */;
