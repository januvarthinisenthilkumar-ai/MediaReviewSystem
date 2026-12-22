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

Run without arguments to open the interactive menu:

```bash
python main.py
```
