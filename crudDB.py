import pymysql

class CRUDDB:
    def __init__(self, host="localhost", user="root", password="", database="db_inovasi_pertanian"):
        try:
            self.connection = pymysql.connect(
                host=host,
                user=user,
                password=password,
                database=database,
                cursorclass=pymysql.cursors.DictCursor
            )
            print("Koneksi ke database berhasil!")
        except Exception as e:
            print(f"Gagal terhubung ke database: {e}")
            self.connection = None

    def fetch_all(self, table_name):
        """Mengambil semua data dari tabel tertentu"""
        if not self.connection:
            print("Tidak ada koneksi ke database.")
            return []
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(f"SELECT * FROM {table_name}")
                result = cursor.fetchall()
                return result
        except Exception as e:
            print(f"Error saat mengambil data: {e}")
            return []

    def tampil_data(self, query):
        """Menampilkan data berdasarkan query manual"""
        if not self.connection:
            print("Tidak ada koneksi ke database.")
            return []
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(query)
                result = cursor.fetchall()
                return result
        except Exception as e:
            print(f"Error saat menampilkan data: {e}")
            return []

    def eksekusi(self, sql, values=None):
        """Menjalankan perintah INSERT, UPDATE, DELETE"""
        if not self.connection:
            print("Tidak ada koneksi ke database.")
            return False
        try:
            with self.connection.cursor() as cursor:
                cursor.execute(sql, values)
                self.connection.commit()
                print("Perintah SQL berhasil dieksekusi.")
                return True
        except Exception as e:
            print(f"Error saat eksekusi SQL: {e}")
            return False

    def tutup_koneksi(self):
        """Alias agar tetap kompatibel dengan nama lama"""
        self.close()

    def close(self):
        """Menutup koneksi"""
        if self.connection:
            self.connection.close()
            print("Koneksi ke database ditutup.")
