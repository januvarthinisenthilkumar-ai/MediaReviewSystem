# Media Review System

A modular Python application for managing users, media, and reviews.

## Run

```bash
python main.py --version
```

Initialize the PostgreSQL tables:

```bash
python main.py init-db
```

Register a user:

```bash
python main.py register --name "Alex" --email "alex@example.com"
```

Find a user:

```bash
python main.py get-user --id 1
```

View all media:

```bash
py main.py list
```
Add reviews

```bash
py main.py add-review --user-id 1 --media-id 6 --rating 4 --comment "Nice cast"
```

Get media by title

```bash
py main.py get-media --title inception
```

Get top rated

```bash
py main.py get-top-rated
```

Get recommendation

```bash
py main.py recommend --user-id 1 - recommendations
```

Add a favorite media:

```bash
python main.py favorite --user-id 1 --media-id 6
```

Get unread notifications for a media:

```bash
python main.py --notification 6
```

