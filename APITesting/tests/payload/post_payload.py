from faker import Faker

fake = Faker()

def new_post_payload():
    payload = {
        "title": fake.sentence(nb_words=6),
        "body": fake.paragraph(nb_sentences=5),
        "userId": fake.random_int(1,100)
    }

    return payload

def patch_post_payload():
    payload = {
        "title": fake.sentence(nb_words=6)
    }

    return payload