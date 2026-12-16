# EPFL Campus Water Portal (frontend)

## Redis

The backend uses Redis to cache the results of the S3 bucket queries. The Redis server is started in a Docker container.

Run Redis
```
make redis-up
```

Stop Redis
```
make redis-stop
```

## How to run

Copy `.env.example` from the repository root to `.env` in the same folder, and fill in the InfluxDB and S3 settings (`make run` reads `../.env`).

Run Locally
```
make install; make run
```

Swagger docs
```
http://localhost:8000/docs
```

To provide .env use Dockerfile.
```
Path : ./Dockerfile
```
