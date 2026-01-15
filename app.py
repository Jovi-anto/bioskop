# from flask import Flask, render_template, request, redirect, url_for, flash, abort
# from flask_sqlalchemy import SQLAlchemy
# from datetime import datetime
# import json

# # --- TAMBAHAN IMPORT BARU ---
# from werkzeug.security import generate_password_hash, check_password_hash
# from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user

# app = Flask(__name__)
# app.secret_key = 'kunci_rahasia_anda'

# # Database Config
# app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:@localhost/bioskop'
# app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# db = SQLAlchemy(app)

# # --- KONFIGURASI FLASK-LOGIN ---
# login_manager = LoginManager()
# login_manager.init_app(app)
# login_manager.login_view = 'login' # Jika belum login, lempar ke halaman 'login'

# @login_manager.user_loader
# def load_user(user_id):
#     return User.query.get(int(user_id))

# # --- MODELS (Update Model User) ---

# class User(UserMixin, db.Model): # Tambahkan UserMixin
#     __tablename__ = 'users'
#     id = db.Column(db.Integer, primary_key=True)
#     username = db.Column(db.String(100), unique=True)
#     email = db.Column(db.String(100), unique=True)
#     password = db.Column(db.String(255))
#     role = db.Column(db.String(20), default='user')

# # ... (Model Cinema, Studio, Movie, Showtime, Booking TETAP SAMA seperti sebelumnya) ...
# # Pastikan Model-model lama tetap ada di sini, saya singkat agar tidak kepanjangan.
# class Cinema(db.Model):
#     __tablename__ = 'cinemas'
#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(255))
#     location = db.Column(db.String(255))

# class Studio(db.Model):
#     __tablename__ = 'studios'
#     id = db.Column(db.Integer, primary_key=True)
#     cinema_id = db.Column(db.Integer, db.ForeignKey('cinemas.id'))
#     name = db.Column(db.String(255))

# class Movie(db.Model):
#     __tablename__ = 'movies'
#     id = db.Column(db.Integer, primary_key=True)
#     title = db.Column(db.String(255))
#     genre = db.Column(db.String(100))
#     duration = db.Column(db.Integer)
#     synopsis = db.Column(db.Text)
#     poster_url = db.Column(db.String(255))

# class Showtime(db.Model):
#     __tablename__ = 'showtimes'
#     id = db.Column(db.Integer, primary_key=True)
#     movie_id = db.Column(db.ForeignKey('movies.id'))
#     studio_id = db.Column(db.ForeignKey('studios.id'))
#     start_time = db.Column(db.DateTime)
#     ticket_price = db.Column(db.Numeric(10, 2))
#     movie = db.relationship('Movie', backref='showtimes')
#     studio = db.relationship('Studio', backref='showtimes')

# class Booking(db.Model):
#     __tablename__ = 'bookings'
#     id = db.Column(db.Integer, primary_key=True)
#     showtime_id = db.Column(db.ForeignKey('showtimes.id'))
#     user_id = db.Column(db.ForeignKey('users.id')) # Update relasi ke User
#     seats_booked = db.Column(db.Text)
#     booking_time = db.Column(db.DateTime, default=datetime.utcnow)
#     total_price = db.Column(db.Numeric(10, 2))
#     status = db.Column(db.String(20), default='confirmed')
#     showtime = db.relationship('Showtime')
#     user = db.relationship('User') # Relasi balik ke user

# # --- AUTH ROUTES (Login, Register, Logout) ---

# @app.route('/login', methods=['GET', 'POST'])
# def login():
#     if request.method == 'POST':
#         email = request.form['email']
#         password = request.form['password']
#         user = User.query.filter_by(email=email).first()
        
#         if user and check_password_hash(user.password, password):
#             login_user(user)
            
#             # Cek role, jika admin langsung ke dashboard
#             if user.role == 'admin':
#                 return redirect(url_for('admin_dashboard'))
#             return redirect(url_for('index'))
#         else:
#             flash('Login gagal. Cek email dan password.', 'error')
            
#     return render_template('auth/login.html')

# @app.route('/register', methods=['GET', 'POST'])
# def register():
#     if request.method == 'POST':
#         username = request.form['username']
#         email = request.form['email']
#         password = request.form['password']
        
#         # Cek email kembar
#         if User.query.filter_by(email=email).first():
#             flash('Email sudah terdaftar!', 'error')
#             return redirect(url_for('register'))
            
#         hashed_pw = generate_password_hash(password, method='pbkdf2:sha256')
        
#         # Default user biasa
#         new_user = User(username=username, email=email, password=hashed_pw, role='user')
#         db.session.add(new_user)
#         db.session.commit()
        
#         flash('Registrasi berhasil! Silakan login.', 'success')
#         return redirect(url_for('login'))
        
#     return render_template('auth/register.html')

# @app.route('/logout')
# @login_required
# def logout():
#     logout_user()
#     return redirect(url_for('index'))

# # --- MAIN ROUTES ---

# @app.route('/')
# def index():
#     movies = Movie.query.all()
#     return render_template('index.html', movies=movies)

# @app.route('/movie/<int:movie_id>')
# def movie_detail(movie_id):
#     movie = Movie.query.get_or_404(movie_id)
#     showtimes = Showtime.query.filter_by(movie_id=movie_id).order_by(Showtime.start_time).all()
#     return render_template('movie_detail.html', movie=movie, showtimes=showtimes)

# @app.route('/book/<int:showtime_id>', methods=['GET', 'POST'])
# @login_required  # WAJIB LOGIN UNTUK BOOKING
# def booking(showtime_id):
#     showtime = Showtime.query.get_or_404(showtime_id)
    
#     if request.method == 'POST':
#         selected_seats = request.form.get('selected_seats')
#         if not selected_seats:
#             flash("Pilih kursi dulu!", "error")
#             return redirect(url_for('booking', showtime_id=showtime_id))
        
#         seat_list = selected_seats.split(',')
#         total_price = len(seat_list) * showtime.ticket_price
        
#         new_booking = Booking(
#             showtime_id=showtime.id,
#             user_id=current_user.id, # PAKAI ID USER YG SEDANG LOGIN
#             seats_booked=json.dumps(seat_list),
#             total_price=total_price,
#             status='confirmed'
#         )
#         db.session.add(new_booking)
#         db.session.commit()
        
#         flash(f"Booking Berhasil! Kursi: {selected_seats}", "success")
#         return redirect(url_for('index'))

#     existing_bookings = Booking.query.filter_by(showtime_id=showtime_id).all()
#     taken_seats = []
#     for b in existing_bookings:
#         try:
#             taken_seats.extend(json.loads(b.seats_booked))
#         except: pass
            
#     rows = ['A', 'B', 'C', 'D', 'E']
#     cols = range(1, 7)
#     return render_template('booking.html', showtime=showtime, rows=rows, cols=cols, taken_seats=taken_seats)

# # --- ADMIN ROUTES (DIPROTEKSI) ---

# # Decorator khusus untuk cek Admin
# def admin_only(func):
#     @login_required # Pastikan login dulu
#     def wrapper(*args, **kwargs):
#         if current_user.role != 'admin':
#             abort(403) # Forbidden jika bukan admin
#         return func(*args, **kwargs)
#     # Fix flask name collision issue
#     wrapper.__name__ = func.__name__
#     return wrapper

# @app.route('/admin')
# @admin_only # Hanya Admin
# def admin_dashboard():
#     movie_count = Movie.query.count()
#     showtime_count = Showtime.query.count()
#     booking_count = Booking.query.count()
#     total_income = db.session.query(db.func.sum(Booking.total_price)).scalar() or 0
#     return render_template('admin/dashboard.html', movie_count=movie_count, showtime_count=showtime_count, booking_count=booking_count, total_income=total_income)

# # ... (Route Admin Movies, Showtimes, Bookings SAMA SEPERTI SEBELUMNYA) ...
# # Cukup tambahkan decorator @admin_only di atas setiap def route admin lainnya.
# # Contoh:
# # @app.route('/admin/movies')
# # @admin_only
# @app.route('/admin/movies')
# @admin_only  # <-- Tambahkan proteksi
# def admin_movies():
#     movies = Movie.query.all()
#     return render_template('admin/movie_list.html', movies=movies)

# @app.route('/admin/showtimes')
# @admin_only
# def admin_showtimes():
#     # Ambil semua data jadwal tayang
#     showtimes = Showtime.query.all()
#     # Pastikan file template 'admin/showtime_list.html' sudah ada
#     return render_template('admin/showtime_list.html', showtimes=showtimes)

# @app.route('/admin/bookings')
# @admin_only
# def admin_bookings():
#     # Ambil semua data booking
#     bookings = Booking.query.all()
#     # Pastikan file template 'admin/booking_list.html' sudah ada
#     return render_template('admin/booking_list.html', bookings=bookings)

# # --- CRUD MOVIE (TAMBAH, EDIT, HAPUS) ---

# @app.route('/admin/movies/add', methods=['GET', 'POST'])
# @admin_only
# def add_movie():
#     if request.method == 'POST':
#         title = request.form['title']
#         genre = request.form['genre']
#         duration = request.form['duration']
#         synopsis = request.form['synopsis']
#         poster_url = request.form['poster_url']

#         new_movie = Movie(
#             title=title, 
#             genre=genre, 
#             duration=duration, 
#             synopsis=synopsis, 
#             poster_url=poster_url
#         )
#         db.session.add(new_movie)
#         db.session.commit()
#         flash('Film berhasil ditambahkan!', 'success')
#         return redirect(url_for('admin_movies'))
        
#     # Kita pakai satu template untuk Add dan Edit agar hemat file
#     return render_template('admin/movie_form.html', movie=None, title="Tambah Film")

# @app.route('/admin/movies/edit/<int:id>', methods=['GET', 'POST'])
# @admin_only
# def edit_movie(id):
#     movie = Movie.query.get_or_404(id)
#     if request.method == 'POST':
#         movie.title = request.form['title']
#         movie.genre = request.form['genre']
#         movie.duration = request.form['duration']
#         movie.synopsis = request.form['synopsis']
#         movie.poster_url = request.form['poster_url']
        
#         db.session.commit()
#         flash('Film berhasil diupdate!', 'success')
#         return redirect(url_for('admin_movies'))
        
#     return render_template('admin/movie_form.html', movie=movie, title="Edit Film")

# @app.route('/admin/movies/delete/<int:id>')
# @admin_only
# def delete_movie(id):
#     movie = Movie.query.get_or_404(id)
    
#     # Hapus showtimes terkait dulu agar tidak error foreign key
#     Showtime.query.filter_by(movie_id=movie.id).delete()
    
#     db.session.delete(movie)
#     db.session.commit()
#     flash('Film berhasil dihapus!', 'success')
#     return redirect(url_for('admin_movies'))


# if __name__ == '__main__':
#     app.run(debug=True)

from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import json
from ncclient import manager

app = Flask(__name__)
app.secret_key = 'kunci_rahasia_anda'

# Konfigurasi Database (Sesuaikan password jika ada, default xampp kosong)
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql://root:@localhost/bioskop'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# --- MAPPING MODEL SESUAI DATABASE ANDA ---

class Cinema(db.Model):
    __tablename__ = 'cinemas'
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255))
    location = db.Column(db.String(255))

class Studio(db.Model):
    __tablename__ = 'studios'
    id = db.Column(db.Integer, primary_key=True)
    cinema_id = db.Column(db.Integer, db.ForeignKey('cinemas.id'))
    name = db.Column(db.String(255))
   

class Movie(db.Model):
    __tablename__ = 'movies'
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(255))
    genre = db.Column(db.String(100))
    duration = db.Column(db.Integer)
    synopsis = db.Column(db.Text)
    poster_url = db.Column(db.String(255))

class Showtime(db.Model):
    __tablename__ = 'showtimes'
    id = db.Column(db.Integer, primary_key=True)
    movie_id = db.Column(db.Integer, db.ForeignKey('movies.id'))
    studio_id = db.Column(db.Integer, db.ForeignKey('studios.id'))
    start_time = db.Column(db.DateTime)
    ticket_price = db.Column(db.Numeric(10, 2))
    
    movie = db.relationship('Movie', backref='showtimes')
    studio = db.relationship('Studio', backref='showtimes')

class Booking(db.Model):
    __tablename__ = 'bookings'
    id = db.Column(db.Integer, primary_key=True)
    showtime_id = db.Column(db.Integer, db.ForeignKey('showtimes.id'))
    user_id = db.Column(db.Integer, default=1) 
    seats_booked = db.Column(db.Text)
    booking_time = db.Column(db.DateTime, default=datetime.utcnow)
    total_price = db.Column(db.Numeric(10, 2))
    status = db.Column(db.Enum('pending', 'confirmed', 'cancelled'), default='confirmed')
    # Ini berfungsi agar 'booking.showtime' bisa memanggil data jadwal lengkap
    showtime = db.relationship('Showtime', backref='bookings')


@app.route('/')
def index():
    movies = Movie.query.all()
    return render_template('index.html', movies=movies)

@app.route('/movie/<int:movie_id>')
def movie_detail(movie_id):
    movie = Movie.query.get_or_404(movie_id)
    # Ambil jadwal tayang yang belum lewat
    showtimes = Showtime.query.filter_by(movie_id=movie_id).order_by(Showtime.start_time).all()
    return render_template('movie_detail.html', movie=movie, showtimes=showtimes)

@app.route('/book/<int:showtime_id>', methods=['GET', 'POST'])
def booking(showtime_id):
    showtime = Showtime.query.get_or_404(showtime_id)
    
    if request.method == 'POST':
        selected_seats = request.form.get('selected_seats') # String: "A1,B2"
        if not selected_seats:
            flash("Pilih kursi terlebih dahulu!", "error")
            return redirect(url_for('booking', showtime_id=showtime_id))
        
        seat_list = selected_seats.split(',')
        total_price = len(seat_list) * showtime.ticket_price
        
        # Simpan ke database
        new_booking = Booking(
            showtime_id=showtime.id,
            seats_booked=json.dumps(seat_list),
            total_price=total_price,
            status='confirmed'
        )
        db.session.add(new_booking)
        db.session.commit()
        
        flash(f"Berhasil booking kursi: {selected_seats}", "success")
        return redirect(url_for('index'))

    # Logika untuk mengecek kursi yang sudah terisi
    existing_bookings = Booking.query.filter_by(showtime_id=showtime_id).all()
    taken_seats = []
    for b in existing_bookings:
        try:
            # Load dari JSON string database
            taken_seats.extend(json.loads(b.seats_booked))
        except:
            pass # Handle jika format error
            
    # Buat Layout Kursi (Contoh 5 baris x 6 kolom)
    rows = ['A', 'B', 'C', 'D', 'E']
    cols = range(1, 7)
    
    return render_template('booking.html', showtime=showtime, rows=rows, cols=cols, taken_seats=taken_seats)

@app.route('/admin/movies')
def admin_movies():
    movies = Movie.query.all()
    return render_template('admin/movie_list.html', movies=movies)

# 2. CREATE - Menambah Film Baru
@app.route('/admin/movies/add', methods=['GET', 'POST'])
def add_movie():
    if request.method == 'POST':
        # Ambil data dari form HTML
        title = request.form['title']
        genre = request.form['genre']
        duration = request.form['duration']
        synopsis = request.form['synopsis']
        poster_url = request.form['poster_url']
        
        # Masukkan ke database
        new_movie = Movie(title=title, genre=genre, duration=duration, synopsis=synopsis, poster_url=poster_url)
        db.session.add(new_movie)
        db.session.commit()
        
        flash('Film berhasil ditambahkan!', 'success')
        return redirect(url_for('admin_movies'))
        
    return render_template('admin/movie_form.html', movie=None, title="Tambah Film")

# 3. UPDATE - Edit Film
@app.route('/admin/movies/edit/<int:id>', methods=['GET', 'POST'])
def edit_movie(id):
    movie = Movie.query.get_or_404(id)
    
    if request.method == 'POST':
        movie.title = request.form['title']
        movie.genre = request.form['genre']
        movie.duration = request.form['duration']
        movie.synopsis = request.form['synopsis']
        movie.poster_url = request.form['poster_url']
        
        db.session.commit()
        flash('Film berhasil diupdate!', 'success')
        return redirect(url_for('admin_movies'))
        
    return render_template('admin/movie_form.html', movie=movie, title="Edit Film")

# 4. DELETE - Hapus Film
@app.route('/admin/movies/delete/<int:id>', methods=['POST'])
def delete_movie(id):
    movie = Movie.query.get_or_404(id)
    db.session.delete(movie)
    db.session.commit()
    flash('Film berhasil dihapus.', 'success')
    return redirect(url_for('admin_movies'))

# 1. READ - Daftar Jadwal
@app.route('/admin/showtimes')
def admin_showtimes():
    # Urutkan berdasarkan waktu tayang terbaru
    showtimes = Showtime.query.order_by(Showtime.start_time.desc()).all()
    return render_template('admin/showtime_list.html', showtimes=showtimes)

# 2. CREATE - Tambah Jadwal
@app.route('/admin/showtimes/add', methods=['GET', 'POST'])
def add_showtime():
    if request.method == 'POST':
        movie_id = request.form['movie_id']
        studio_id = request.form['studio_id']
        start_time_str = request.form['start_time'] # Format dari HTML: 'YYYY-MM-DDTHH:MM'
        ticket_price = request.form['ticket_price']
        
        # Konversi string waktu ke object datetime python
        start_time_obj = datetime.strptime(start_time_str, '%Y-%m-%dT%H:%M')
        
        new_showtime = Showtime(
            movie_id=movie_id,
            studio_id=studio_id,
            start_time=start_time_obj,
            ticket_price=ticket_price
        )
        db.session.add(new_showtime)
        db.session.commit()
        
        flash('Jadwal tayang berhasil ditambahkan!', 'success')
        return redirect(url_for('admin_showtimes'))

    # Kita butuh data film & studio untuk Dropdown
    movies = Movie.query.all()
    studios = Studio.query.all()
    return render_template('admin/showtime_form.html', showtime=None, movies=movies, studios=studios, title="Tambah Jadwal")

# 3. UPDATE - Edit Jadwal
@app.route('/admin/showtimes/edit/<int:id>', methods=['GET', 'POST'])
def edit_showtime(id):
    showtime = Showtime.query.get_or_404(id)
    
    if request.method == 'POST':
        showtime.movie_id = request.form['movie_id']
        showtime.studio_id = request.form['studio_id']
        
        # Update waktu
        start_time_str = request.form['start_time']
        showtime.start_time = datetime.strptime(start_time_str, '%Y-%m-%dT%H:%M')
        
        showtime.ticket_price = request.form['ticket_price']
        
        db.session.commit()
        flash('Jadwal berhasil diupdate!', 'success')
        return redirect(url_for('admin_showtimes'))
    
    movies = Movie.query.all()
    studios = Studio.query.all()
    return render_template('admin/showtime_form.html', showtime=showtime, movies=movies, studios=studios, title="Edit Jadwal")

# 4. DELETE - Hapus Jadwal
@app.route('/admin/showtimes/delete/<int:id>', methods=['POST'])
def delete_showtime(id):
    showtime = Showtime.query.get_or_404(id)
    db.session.delete(showtime)
    db.session.commit()
    flash('Jadwal berhasil dihapus.', 'success')
    return redirect(url_for('admin_showtimes'))

@app.route('/admin/bookings')
def admin_bookings():
    # Urutkan dari booking terbaru
    bookings = Booking.query.order_by(Booking.booking_time.desc()).all()
    
    return render_template('admin/booking_list.html', bookings=bookings)

@app.route('/admin/bookings/delete/<int:id>', methods=['POST'])
def delete_booking(id):
    booking = Booking.query.get_or_404(id)
    db.session.delete(booking)
    db.session.commit()
    flash('Data booking berhasil dihapus.', 'success')
    return redirect(url_for('admin_bookings'))

@app.route('/admin')
def admin_dashboard():
    # Menghitung jumlah data untuk statistik
    movie_count = Movie.query.count()
    showtime_count = Showtime.query.count()
    booking_count = Booking.query.count()
    
    # Menghitung total uang masuk (Sum total_price)
    total_income = db.session.query(db.func.sum(Booking.total_price)).scalar() or 0
    
    return render_template('admin/dashboard.html', 
    movie_count=movie_count,
    showtime_count=showtime_count,
    booking_count=booking_count,
    total_income=total_income)

# @app.route('/admin/get_netconf_hostname/<server_ip>')
# def get_netconf_hostname(server_ip):
#     USERNAME = 'jovi'
#     PASSWORD = '18062003' 
#     PORT = 830 
    
#     hostname_filter = """
#     <filter>
#       <native xmlns="http://www.cisco.com/nx/nx-os/cfg">
#         <hostname/>
#       </native>
#     </filter>
#     """ 
    
#     try:
#         with manager.connect(host=server_ip,
#                              port=PORT,
#                              username=USERNAME,
#                              password=PASSWORD,
#                              timeout=10,
#                              hostkey_verify=False) as m: 
            
#             flash(f"Berhasil terhubung ke perangkat NETCONF {server_ip}...", "info")
            
#             # 2. Kirim operasi <get-config> dengan filter
#             # Source 'running' artinya mengambil konfigurasi yang sedang aktif
#             response = m.get_config(source='running', filter=('subtree', hostname_filter))
            
#             # 3. Ambil dan parse hasil
#             # Isi response adalah objek yang mengandung data XML
#             raw_xml = response.xml # XML mentah
            
#             # Tampilkan hasilnya (Biasanya Anda perlu parsing XML ini lebih lanjut)
#             return render_template('admin/netconf_result.html', ip=server_ip, operation="GET Hostname", output=raw_xml)
            
#     except manager.NCClientError as e:
#         flash(f"Terjadi error NETCONF: {e}", "error")
#         return f"NETCONF Error: {e}"
#     except Exception as e:
#         flash(f"Koneksi gagal ke {server_ip} (Port {PORT}): {e}", "error")
#         return f"Koneksi Gagal: {e}"

if __name__ == '__main__':
    app.run(debug=True)