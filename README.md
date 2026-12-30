��# myportofolio

Ini adalah latihan branch Git.

### Tugas 1
1. Ya, saya menggunakan elemen semantik HTML5 seperti `<section>` dan `<article>`. Elemen `<section>` saya gunakan untuk memisahkan bagian utama website, seperti bagian profil dan skills, sedangkan `<article>` saya gunakan untuk setiap item skill. Penggunaan elemen semantik membantu saya membuat struktur HTML menjadi lebih rapi, mudah dibaca, dan memudahkan saya ketika mengatur CSS untuk setiap bagian.
2. Tantangan yang saya temukan saat membuat website responsive adalah mengatur tata letak agar tetap rapi pada ukuran layar yang berbeda. Pada tampilan desktop, bagian skills ditampilkan dalam tiga kolom, sedangkan pada tampilan mobile saya mengubahnya menjadi satu kolom menggunakan media query. Saya memprioritaskan ukuran dan posisi elemen agar teks tetap mudah dibaca dan setiap bagian tidak terlalu sempit ketika ditampilkan pada layar yang lebih kecil.
3. Batasan yang saya rasakan dari static web adalah konten yang ditampilkan masih tetap dan belum dapat berubah secara dinamis berdasarkan data atau interaksi pengguna. Untuk pengembangan selanjutnya, saya ingin menambahkan fitur dinamis seperti menampilkan data project dari database dan memungkinkan konten portofolio diperbarui tanpa harus mengubah HTML secara langsung.

### AI Disclosure
Saya menggunakan ChatGPT sebagai alat bantu dalam mengerjakan tugas ini. ChatGPT digunakan untuk membantu memahami instruksi tugas, memberikan saran struktur HTML dan CSS untuk section Skills, membantu membuat tampilan responsive, serta membantu proses debugging ketika perubahan CSS belum muncul pada halaman. Saya tetap melakukan implementasi, pengujian, dan penyesuaian kode secara langsung pada proyek saya.

### Tugas 2

1. Ketika pengguna membuka halaman `/projects/`, permintaan pertama kali diterima oleh `urls.py` pada project `portofolio`, kemudian diteruskan ke `urls.py` pada aplikasi `main`. Route tersebut memanggil fungsi `show_projects` di `views.py`. View mengambil seluruh data `Project` dari model menggunakan `Project.objects.all()`, memasukkannya ke dalam `context`, lalu mengirimkan data tersebut ke template `projects.html`. Template menggunakan Django Template Language untuk menampilkan seluruh data project di browser.

2. Data project sebaiknya disimpan pada model karena data dan tampilan memiliki tanggung jawab yang berbeda. Template hanya bertugas menampilkan data, sedangkan model menyimpan dan mengelola data. Dengan cara ini, penambahan atau perubahan project cukup dilakukan pada database tanpa perlu mengubah HTML, sehingga aplikasi lebih mudah dipelihara dan dikembangkan.

3. `makemigrations` digunakan untuk membuat file migrasi berdasarkan perubahan pada model Django, sedangkan `migrate` menerapkan file migrasi tersebut ke database. Contohnya, ketika saya menambahkan model `Project` pada `models.py`, saya menjalankan `python manage.py makemigrations` untuk membuat file `0002_project.py`, kemudian menjalankan `python manage.py migrate` agar tabel `Project` dibuat di database.

### Tugas 3

#### 1. Mengapa kita perlu menggunakan ModelForm daripada membuat form secara manual dengan HTML? Apa keuntungan menggunakan ModelForm? Jelaskan juga fungsi csrf_token pada form!

ModelForm mempermudah pembuatan form karena form dapat dibuat langsung berdasarkan model yang sudah ada di Django. Dengan ModelForm, kita tidak perlu membuat setiap input dan proses validasinya secara manual. ModelForm juga dapat membantu proses penyimpanan data ke database melalui method `save()`.

Pada tugas ini, saya menggunakan `ExperienceForm` yang terhubung dengan model `Experience`. Field seperti title, description, category, thumbnail, dan ended_at dapat digunakan langsung pada form.

`csrf_token` berfungsi sebagai perlindungan terhadap serangan Cross-Site Request Forgery (CSRF). Token ini memastikan bahwa request POST yang dikirim melalui form berasal dari halaman aplikasi yang valid.

#### 2. Apa perbedaan antara JSON dan XML dalam konteks pengiriman data?

JSON (JavaScript Object Notationmenyimpan data dengan struktur key-value dan array. Format JSON relatif ringkas dan mudah digunakan, terutama pada aplikasi web.

XML (Extensible Markup Language) menggunakan tag pembuka dan penutup untuk menyusun data. Karena menggunakan banyak tag, XML biasanya lebih panjang dibandingkan JSON.

Dalam pengiriman data pada aplikasi web, JSON sering digunakan karena formatnya lebih sederhana dan mudah diproses oleh berbagai aplikasi.

#### 3. Jelaskan alur data dari database sampai ditampilkan ke pengguna setelah melalui proses JSON serialization dan deserialization!

Pada implementasi tugas ini, data `Experience` pertama kali diambil dari database menggunakan Django ORM melalui `Experience.objects.all()`.

Data tersebut kemudian diubah menjadi format JSON menggunakan `serializers.serialize("json", experiences)` pada fungsi `get_experiences_json()`.

Pada fungsi `show_experience()`, hasil JSON tersebut dibaca kembali menggunakan `serializers.deserialize()`. Hasil deserialization kemudian diubah kembali menjadi object `Experience`.

Object tersebut dimasukkan ke dalam context dengan nama `experience_list` dan dikirim ke template `experience.html`. Template kemudian melakukan perulangan terhadap `experience_list` untuk menampilkan data Experience kepada pengguna.

Alurnya dapat diringkas menjadi:

`Database -> QuerySet Experience -> JSON Serialization -> JSON -> Deserialization -> Object Experience -> Template -> Pengguna`

#### AI Disclosure

Saya menggunakan ChatGPT sebagai alat bantu selama pengerjaan Tugas 3. ChatGPT digunakan untuk membantu memecah requirement tugas menjadi langkah-langkah implementasi, membantu menyusun struktur `ModelForm`, fungsi Create, Update, Delete, JSON serialization/deserialization, URL routing, serta membantu proses debugging.

Saya memberikan konteks berupa struktur model, kode yang sedang digunakan, hasil terminal, dan error atau hasil tampilan aplikasi. Saran yang diberikan kemudian saya terapkan, sesuaikan dengan struktur proyek saya, dan saya uji secara langsung melalui development server Django.

### Tugas 4

Pada Tugas 4, saya mengimplementasikan autentikasi dan otorisasi pada website portofolio menggunakan sistem autentikasi bawaan Django.

#### Implementasi Authentication

Website menyediakan fitur Register, Login, dan Logout menggunakan `UserCreationForm`, `AuthenticationForm`, serta fungsi `login()` dan `logout()` dari Django.

Informasi sesi login juga ditampilkan menggunakan cookie `last_login`. Cookie dibuat ketika pengguna berhasil login dan dihapus ketika pengguna melakukan logout.

#### Implementasi Authorization

Saya menerapkan empat tingkat hak akses:

1. **Pengunjung tanpa login**
   - Dapat melihat halaman Profile, Experience, dan Projects.
   - Harus login sebelum memberikan star.
   - Tidak dapat membuat, mengubah, atau menghapus data.

2. **Pengguna biasa**
   - Dapat melihat seluruh data portofolio.
   - Dapat memberikan dan membatalkan star pada Project.
   - Tidak dapat membuat, mengubah, atau menghapus data portofolio.

3. **Editor**
   - Memiliki seluruh hak pengguna biasa.
   - Dapat mengubah Project dan Experience.
   - Tidak dapat membuat atau menghapus data.
   - Role Editor diimplementasikan menggunakan Django Group bernama `Editor`.

4. **Superuser**
   - Dapat melihat dan memberikan star pada Project.
   - Dapat membuat, mengubah, dan menghapus Project dan Experience.

Pemeriksaan hak akses dilakukan pada sisi server menggunakan `@login_required`, `request.user.is_superuser`, dan pemeriksaan keanggotaan Django Group. Akses yang tidak diizinkan untuk pengguna yang sudah login menghasilkan `403 Forbidden`.

Pada sisi template, tombol Add, Edit, dan Delete juga ditampilkan sesuai hak akses masing-masing pengguna.

#### Implementasi Star Project

Model `Project` memiliki relasi `ManyToManyField` dengan model `User` melalui field `starred_by`.

Pengguna yang sudah login dapat memberikan atau membatalkan star melalui fungsi `toggle_star`. Request dilakukan menggunakan method POST dan dilindungi dengan `{% csrf_token %}`.

Setiap pengguna hanya dapat memberikan satu star pada Project yang sama. Halaman Projects juga menampilkan jumlah star pada masing-masing Project serta status Star/Unstar pengguna.

#### Keamanan Endpoint JSON

Endpoint JSON untuk Projects dan Experience tetap dapat digunakan. Pada endpoint Projects, field `starred_by` tidak disertakan dalam hasil serialization sehingga relasi pengguna tidak diekspos melalui endpoint JSON publik.

#### AI Disclosure

Saya menggunakan ChatGPT sebagai alat bantu selama pengerjaan Tugas 4. ChatGPT digunakan untuk membantu memahami requirement autentikasi dan otorisasi, memecah pengerjaan menjadi langkah-langkah yang lebih kecil, serta membantu implementasi role pengguna biasa, Editor, dan superuser.

Saya memberikan konteks berupa kode `models.py`, `views.py`, `urls.py`, template, output terminal, dan pesan error Django. ChatGPT membantu memberikan saran untuk implementasi `login_required`, server-side authorization, Django Group untuk role Editor, `ManyToManyField` untuk fitur Star, CSRF protection, serta pengecekan endpoint JSON.

Strategi prompting yang saya gunakan adalah memberikan kode terbaru setelah setiap perubahan dan meminta bantuan untuk memperbaiki atau melanjutkan bagian berikutnya. Saya kemudian menerapkan saran tersebut secara manual dan menguji setiap role melalui development server.

Dalam prosesnya, hasil dari AI tidak langsung digunakan tanpa pengecekan. Beberapa implementasi perlu disesuaikan kembali dengan struktur project, requirement tugas, dan hasil pengujian. Saya melakukan pengujian manual terhadap akses guest, pengguna biasa, Editor, dan superuser, termasuk pengujian `403 Forbidden`, Star/Unstar, serta endpoint JSON

### Tugas 6

#### Implementasi Django REST Framework

Pada Tugas 6, saya mengimplementasikan Django REST Framework (DRF)
pada bagian Experience di website portofolio pribadi. Implementasi
ini melanjutkan fitur yang telah dibuat pada Tugas 3, 4, dan 5.

Fitur yang diimplementasikan meliputi:

- Pembuatan ExperienceSerializer menggunakan ModelSerializer.
- Validasi input menggunakan strip_tags.
- Penerapan permission berdasarkan empat peran pengguna.
- Implementasi REST API untuk operasi CRUD.
- Implementasi fitur star dan unstar.
- Pencarian Experience berdasarkan judul.
- Integrasi API dengan JavaScript menggunakan Fetch API.
- Penanganan error menggunakan toast notification.
- Pengujian API menggunakan APITestCase.

#### Daftar Endpoint API

| Method | Endpoint | Fungsi |
| --- | --- | --- |
| GET | `/api/v1/experiences/` | Menampilkan seluruh Experience |
| GET | `/api/v1/experiences/?title=keyword` | Mencari Experience |
| POST | `/api/v1/experiences/` | Menambahkan Experience |
| GET | `/api/v1/experiences/<uuid>/` | Menampilkan detail Experience |
| PUT | `/api/v1/experiences/<uuid>/` | Memperbarui data secara keseluruhan |
| PATCH | `/api/v1/experiences/<uuid>/` | Memperbarui sebagian data |
| DELETE | `/api/v1/experiences/<uuid>/` | Menghapus Experience |
| POST | `/api/v1/experiences/<uuid>/star/` | Memberikan atau membatalkan star |

#### Hak Akses Pengguna

| Fitur | Guest | User | Editor | Owner |
| --- | --- | --- | --- | --- |
| Melihat data | Ya | Ya | Ya | Ya |
| Mencari data | Ya | Ya | Ya | Ya |
| Menambahkan data | Tidak | Tidak | Tidak | Ya |
| Mengubah data | Tidak | Tidak | Ya | Ya |
| Menghapus data | Tidak | Tidak | Tidak | Ya |
| Star dan unstar | Tidak | Ya | Ya | Ya |

#### Cara Menjalankan

Setelah melakukan setup proyek dan mengaktifkan virtual environment,
jalankan perintah berikut.

```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

Browsable API dapat diakses melalui:

- http://127.0.0.1:8000/api/v1/experiences/
- http://127.0.0.1:8000/api/v1/projects/

Untuk menjalankan automated testing, gunakan perintah berikut.

```bash
python manage.py test main
```

#### Pertanyaan Reflektif

1. **Jelaskan apa yang dimaksud dengan REST dan mengapa mengembalikan JSON saja belum cukup untuk menyebut sebuah API sebagai RESTful! Jelaskan pula perbedaan PUT dan PATCH beserta contoh kapan masing-masing sebaiknya digunakan!**

   REST (Representational State Transfer) merupakan gaya arsitektur
   yang digunakan untuk merancang komunikasi antara client dan server
   dengan berorientasi pada resource.

   Mengembalikan JSON saja belum cukup untuk menyebut sebuah API
   sebagai RESTful karena JSON hanya merupakan format pertukaran data.
   Sebuah API juga perlu memperhatikan prinsip REST seperti penggunaan
   URI untuk mengidentifikasi resource, antarmuka yang seragam,
   komunikasi stateless, serta aturan caching.

   Dalam implementasi berbasis HTTP, penggunaan method dan status
   code yang sesuai juga membantu client memahami operasi yang
   dilakukan terhadap suatu resource.

   PUT digunakan untuk mengganti representasi resource secara
   keseluruhan, sedangkan PATCH digunakan untuk memperbarui sebagian
   data dari resource.

   Sebagai contoh, apabila saya ingin memperbarui seluruh informasi
   Experience seperti judul, deskripsi, kategori, dan tanggal selesai,
   saya dapat menggunakan PUT. Apabila saya hanya ingin mengubah
   judul Experience, saya dapat menggunakan PATCH tanpa harus
   mengirimkan seluruh field lainnya.

2. **Jelaskan peran serializer pada Django REST Framework! Apa keuntungannya dibandingkan merakit dictionary secara manual dengan JsonResponse seperti pada Tutorial 05?**

   Serializer berperan dalam mengubah objek model Django menjadi
   tipe data Python yang dapat dirender ke dalam format JSON.
   Serializer juga digunakan untuk memvalidasi data yang diterima
   dari client sebelum data tersebut disimpan ke database.

   Pada implementasi tugas ini, saya menggunakan ExperienceSerializer
   yang merupakan turunan dari ModelSerializer.

   Beberapa keuntungan menggunakan serializer adalah:

   - Mengurangi penulisan kode yang berulang.
   - Mempermudah proses validasi input.
   - Mempermudah proses pembuatan dan pembaruan data.
   - Mengatur field yang boleh dibaca atau diubah oleh pengguna.
   - Menjaga konsistensi struktur respons API.
   - Mempermudah pemeliharaan kode.

   Pada Tutorial 05, saya perlu menyusun dictionary secara manual
   untuk setiap data yang akan dikembalikan melalui JsonResponse.
   Dengan serializer, proses tersebut dapat dilakukan secara lebih
   terstruktur dan digunakan kembali pada beberapa endpoint.

   Saya juga menggunakan SerializerMethodField untuk menghasilkan
   nilai star_count dan is_starred secara dinamis.

3. **Jelaskan perbedaan autentikasi dan otorisasi pada Django REST Framework! Mengapa hak akses harus diperiksa dengan permission class di server, bukan hanya dengan menyembunyikan tombol di template?**

   Autentikasi merupakan proses untuk mengetahui identitas pengguna
   yang mengirimkan request. Sementara itu, otorisasi merupakan
   proses untuk menentukan tindakan yang diperbolehkan bagi
   pengguna tersebut.

   Pada tugas ini, saya menggunakan SessionAuthentication untuk
   melakukan autentikasi dan permission class untuk mengatur
   otorisasi pengguna.

   Sebagai contoh, pengguna yang sudah login dapat memberikan star
   pada Experience. Namun, hanya Editor dan Owner yang memiliki
   izin untuk mengubah Experience. Operasi penambahan dan
   penghapusan data hanya dapat dilakukan oleh Owner.

   Menyembunyikan tombol pada template hanya membatasi tampilan
   antarmuka pengguna. Pengguna masih dapat mengirimkan request
   secara langsung menuju endpoint API.

   Oleh karena itu, pemeriksaan hak akses harus dilakukan pada
   sisi server menggunakan permission class agar setiap request
   diperiksa sesuai dengan hak akses pengguna dan integritas
   data dapat tetap terjaga.

4. **Jelaskan mengapa permintaan yang mengubah data tetap memerlukan token CSRF ketika API memakai SessionAuthentication! Mengapa test yang memakai force_authenticate tidak cukup untuk membuktikan bahwa perlindungan CSRF berjalan?**

   CSRF (Cross-Site Request Forgery) merupakan serangan yang dapat
   menyebabkan browser pengguna mengirimkan request yang tidak
   dikehendaki dengan memanfaatkan sesi autentikasi pengguna.

   Ketika menggunakan SessionAuthentication, browser dapat
   menyertakan session cookie secara otomatis dalam request
   yang memenuhi ketentuan pengiriman cookie. Oleh karena itu,
   request yang mengubah data seperti POST, PUT, PATCH, dan DELETE
   memerlukan perlindungan CSRF.

   Pada implementasi tugas ini, saya menyertakan token CSRF melalui
   header X-CSRFToken pada request yang mengubah data menggunakan
   Fetch API.

   Penggunaan force_authenticate dalam testing memungkinkan
   pengguna dianggap sudah terautentikasi tanpa melalui mekanisme
   autentikasi sesi yang sebenarnya. Akibatnya, pengujian tersebut
   belum cukup untuk membuktikan bahwa pemeriksaan CSRF berjalan.

   Untuk menguji perlindungan CSRF, saya menggunakan
   APIClient(enforce_csrf_checks=True) dan login() agar proses
   autentikasi dilakukan menggunakan sesi. Setelah itu, saya
   mengirimkan request POST tanpa token CSRF dan memastikan bahwa
   server mengembalikan HTTP 403 Forbidden serta tidak menambahkan
   data baru ke database.

#### AI Disclosure

Dalam pengerjaan Tugas 6, saya menggunakan ChatGPT sebagai alat
bantu untuk memahami materi Django REST Framework, membantu
implementasi kode, melakukan debugging, serta menyusun dokumentasi.

Beberapa bagian yang dibantu oleh AI meliputi:

- Pemeriksaan kesesuaian implementasi dengan checklist Tugas 6.
- Pemahaman cara kerja serializer dan permission class.
- Implementasi Fetch API untuk melakukan PATCH pada Experience.
- Penyusunan automated testing berdasarkan hak akses pengguna.
- Pengujian validasi input dan perlindungan CSRF.
- Identifikasi dan perbaikan kesalahan indentasi pada kode Python.
- Penyusunan dokumentasi dan jawaban pertanyaan reflektif.

Strategi prompting yang saya gunakan adalah memberikan spesifikasi
tugas, potongan kode yang telah dibuat, serta hasil pengujian kepada
AI. Selanjutnya, saya meminta AI untuk memeriksa implementasi
secara bertahap dan memberikan saran perbaikan pada bagian yang
belum memenuhi ketentuan.

Beberapa contoh prompt yang digunakan atau dirangkum dari proses
diskusi adalah:

1. Periksa apakah implementasi serializer dan permission saya
   sudah sesuai dengan ketentuan Tugas 6.
2. Bagaimana cara mengubah fitur Edit Experience agar menggunakan
   metode PATCH melalui Django REST Framework?
3. Periksa skenario automated testing yang masih kurang berdasarkan
   checklist Tugas 6.
4. Bantu saya menemukan penyebab IndentationError berdasarkan
   traceback yang diberikan.

Selama proses pengerjaan, saya menemukan bahwa AI memiliki
keterbatasan dalam mengetahui kondisi aktual proyek lokal dan
susunan kode secara keseluruhan. Beberapa potongan kode yang
disarankan masih perlu disesuaikan dengan struktur proyek,
termasuk indentasi, nama field, dan tipe primary key.

Saya melakukan penyesuaian kode secara manual dan memeriksa
hasil implementasi melalui Django automated testing, Browsable API,
serta browser Developer Tools pada bagian Network. Proses ini
membantu saya memahami hubungan antara frontend, REST API,
permission, dan database.
### Tutorial 10 — Mobile backend

Backend DRF tetap menyediakan GET publik dan permission yang sama: hanya superuser boleh membuat Project/Experience, Editor hanya boleh mengubah Experience, dan pengguna biasa tidak dapat menambah/menghapus entri. TokenAuthentication didahulukan agar token hilang/tidak valid menghasilkan 401; SessionAuthentication tetap mempertahankan CSRF untuk web. CORS terbuka hanya saat development; di production tetapkan CORS_ALLOWED_ORIGINS bila perlu Flutter Web.

```sh
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py test main
python manage.py runserver
```

- POST `/api/v1/auth/token/` dengan JSON username/password → token.
- GET `/api/v1/projects/` dan `/api/v1/experiences/` → array publik.
- POST endpoint list dengan header `Authorization: Token <key>` → 201 bila role pemilik dan data valid.
- POST `/api/v1/auth/logout/` dengan token → 204, token dicabut.
- Flutter: https://github.com/wmfatah/myportofolio_mobile

AI disclosure: ChatGPT memeriksa serializer dan permission yang sudah ada, mengimplementasikan autentikasi token dan konfigurasi CORS berdasarkan PDF Tutorial 10, menyesuaikan pengujian 401 vs 403, serta menambah tes login, token, read/write dan logout. Deployment PWS memerlukan pemilik untuk menerapkan migrasi pada lingkungan server; perubahan GitHub saja tidak menjamin versi production sudah diperbarui.
