from models import db, Girl


def init_girls():
    if Girl.query.first():
        return

    girls = [
        Girl(image="1.jpg"),
        Girl(image="2.jpg"),
        Girl(image="3.jpg"),
        Girl(image="4.jpg"),
        Girl(image="5.jpg"),
        Girl(image="6.jpg"),
        Girl(image="7.jpg"),
        Girl(image="8.jpg"),
    ]

    db.session.add_all(girls)
    db.session.commit()
