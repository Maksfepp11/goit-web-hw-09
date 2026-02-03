from mongoengine import connect, Document, StringField, ReferenceField, ListField, CASCADE


URI = "mongodb+srv://maksumfilyas808_db_user:Maks24092007@cluster0.hlv6ew9.mongodb.net/hw08?retryWrites=true&w=majority&appName=Cluster0"
connect(host=URI, ssl=True)

class Author(Document):
    fullname = StringField(required=True, unique=True)
    born_date = StringField()
    born_location = StringField()
    description = StringField()
    meta = {"collection": "authors"}

class Quote(Document):
    author = ReferenceField(Author, reverse_delete_rule=CASCADE)
    quote = StringField(required=True)
    tags = ListField(StringField())
    meta = {"collection": "quotes"}