# Odoo Project Run Guide

## Start Odoo Service

```bat
net start odoo-server-19.0
```

## Stop Odoo Service

```bat
net stop odoo-server-19.0
```

## Open Odoo In The Browser

Open the following URL:

[http://localhost:8069](http://localhost:8069)



## Shop URL

[http://localhost:8069/shop](http://localhost:8069/shop)

## Odoo Config File

Make sure the PostgreSQL connection settings in the Odoo config file are correct:

`C:\Program Files\Odoo 19.0.20260628\server\odoo.conf`

Check these values:

- `db_host`
- `db_port`
- `db_user`
- `db_password`
- `db_name`

Odoo must be able to connect to PostgreSQL successfully before the project can run.
