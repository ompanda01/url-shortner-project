# Database

MySQL 8.4 runs in Docker (`docker-compose.yml`).

| Setting   | Value                                          |
|-----------|------------------------------------------------|
| Container | `sql`                                          |
| Host      | `127.0.0.1`                                    |
| Port      | `3310` (on your Mac) → `3306` (inside the container) |
| Database  | `url_shortner`                                 |
| User      | `url_shortner` / password from `.env`          |
| Root      | `root` / password from `.env` |

The port is bound to `127.0.0.1` only, so the database cannot be reached from other machines.

## Schema

`init.sql` runs **only the first time** the container starts with an empty volume.

```sql
CREATE TABLE url (
    id            INT AUTO_INCREMENT PRIMARY KEY,
    original_url  VARCHAR(2000) NOT NULL,
    short_url     VARCHAR(100)  UNIQUE NOT NULL,
    clicks        INT           DEFAULT 0 NOT NULL,
    created       TIMESTAMP     DEFAULT CURRENT_TIMESTAMP NOT NULL
);
```

| Column         | Meaning                                  |
|----------------|------------------------------------------|
| `id`           | Row id, auto-incremented                 |
| `original_url` | The long URL                             |
| `short_url`    | The short code (unique)                  |
| `clicks`       | How many times the short URL was opened  |
| `created`      | When the row was created                 |

Sample rows: `google1` → https://www.google.com, `github1` → https://github.com

## Docker commands

```bash
docker compose up -d          # start MySQL in the background
docker compose ps             # check that it is running
docker compose logs -f mysql  # follow the logs (Ctrl + C to exit)
docker compose stop           # stop it (data stays)
docker compose down           # remove the container (data stays in the volume)
```

### Reset the database (deletes all data)

Use this when you change `init.sql`, because it only runs on an empty volume:

```bash
docker compose down -v        # -v also deletes the mysql_data volume
docker compose up -d          # init.sql runs again
```

## MySQL shell

```bash
# from inside the container
docker exec -it sql mysql -u url_shortner -p url_shortner

# from your Mac (needs the mysql client installed)
mysql -h 127.0.0.1 -P 3310 -u url_shortner -p url_shortner
```

Enter the `DB_PASSWORD` from your `.env` when asked.

## Useful queries

```sql
SHOW TABLES;
DESCRIBE url;

SELECT * FROM url;
SELECT * FROM url ORDER BY created DESC LIMIT 10;   -- latest
SELECT short_url, clicks FROM url ORDER BY clicks DESC LIMIT 10;   -- most clicked

SELECT * FROM url WHERE short_url = 'google1';
DELETE FROM url WHERE short_url = 'google1';
```

## Backup and restore

```bash
# backup
docker exec sql sh -c 'mysqldump -u url_shortner -p"$MYSQL_PASSWORD" url_shortner' > backup.sql

# restore
docker exec -i sql sh -c 'mysql -u url_shortner -p"$MYSQL_PASSWORD" url_shortner' < backup.sql
```

## Connecting from DBeaver

1. New Connection → **MySQL**
2. Host `127.0.0.1`, Port `3310`, Database `url_shortner`, User `url_shortner`, Password: the `DB_PASSWORD` from your `.env`
3. **Driver properties** tab:
   - `allowPublicKeyRetrieval` = `true`
   - `useSSL` = `false`
4. Test Connection → Finish

Without step 3, you get the error **"Public Key Retrieval is not allowed"**. MySQL 8 uses `caching_sha2_password` by default, and the driver needs permission to fetch the server's key.

## How the app connects

- `app/settings.py` reads the `DB_*` values from `.env`.
- `app/db.py` opens a connection pool (`DB_POOL_SIZE` connections) when the app starts. `autocommit=True` is set, so every query is saved right away.
- All queries go through `run_query(sql, params)` with `%s` placeholders, which keeps them safe from SQL injection.
