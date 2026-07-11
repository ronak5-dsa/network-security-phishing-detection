from pymongo import MongoClient
uri = "mongodb+srv://raunaksharma192005_db_user:oxWqiBOAjGDxHMXL@cluster0.ldsic3e.mongodb.net/?appName=Cluster0"
client = MongoClient(uri)
try:
    client.admin.command("ping")
    print("Connected successfully")
    client.close()

except Exception as e:
    raise Exception(
        "The following error occurred: ", e)