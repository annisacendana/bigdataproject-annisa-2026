from pymongo import MongoClient

uri = "mongodb+srv://bigdata_project:Jakarta2002@cluster0.da43zoj.mongodb.net/?appName=Cluster0"

try:
    client = MongoClient(uri)
    print("Koneksi berhasil!")
    print(client.list_database_names())
except Exception as e:
    print("Koneksi gagal:", e)
