# Command help

Author: Sornoski. Version: 0.2.0. Contact: sornoski@gmail.com.

Generated from the installed argument parser; examples use no credentials.

## bisec-server --help

```text
usage: - [-h] [--version] [--config CONFIG] [--server SERVER] [--tail TAIL]
         {operations,schema,docs,servers,status,logs,start,stop,restart,call} ...

BisectHosting server CLI. Author: Sornoski. Version: 0.2.0. Contact:
sornoski@gmail.com. License: AGPL-3.0-only. All output is English. Mutating
CLI operations require --execute.

positional arguments:
  {operations,schema,docs,servers,status,logs,start,stop,restart,call}
    operations          List every supported HTTP operation locally
    schema              Print the original public provider OpenAPI schema
    docs                Serve read-only Swagger UI on loopback; no credentials
                        required
    servers             Read server data
    status              Read server data
    logs                Read server data
    start               Preview power action unless --execute is present
    stop                Preview power action unless --execute is present
    restart             Preview power action unless --execute is present
    call                Invoke any documented operation; mutations default to
                        dry-run

options:
  -h, --help            show this help message and exit
  --version             show program's version number and exit
  --config CONFIG       Private external YAML/JSON configuration; not needed
                        for dry-runs or docs
  --server SERVER       Override configured server identifier
  --tail TAIL           Console lines (1-1000)
```

## bisec-server operations --help

```text
usage: - operations [-h]

options:
  -h, --help  show this help message and exit
```

## bisec-server schema --help

```text
usage: - schema [-h] [--output OUTPUT]

options:
  -h, --help       show this help message and exit
  --output OUTPUT  Save schema locally instead of stdout
```

## bisec-server docs --help

```text
usage: - docs [-h] [--port PORT] [--open-browser]

options:
  -h, --help      show this help message and exit
  --port PORT
  --open-browser
```

## bisec-server servers --help

```text
usage: - servers [-h] [--dry-run]

options:
  -h, --help  show this help message and exit
  --dry-run   Preview without credentials or network calls
```

## bisec-server status --help

```text
usage: - status [-h] [--dry-run]

options:
  -h, --help  show this help message and exit
  --dry-run   Preview without credentials or network calls
```

## bisec-server logs --help

```text
usage: - logs [-h] [--dry-run]

options:
  -h, --help  show this help message and exit
  --dry-run   Preview without credentials or network calls
```

## bisec-server start --help

```text
usage: - start [-h] [--dry-run] [--execute]

options:
  -h, --help  show this help message and exit
  --dry-run   Preview without credentials or network calls
  --execute   Send one power request; acceptance is not completion
```

## bisec-server stop --help

```text
usage: - stop [-h] [--dry-run] [--execute]

options:
  -h, --help  show this help message and exit
  --dry-run   Preview without credentials or network calls
  --execute   Send one power request; acceptance is not completion
```

## bisec-server restart --help

```text
usage: - restart [-h] [--dry-run] [--execute]

options:
  -h, --help  show this help message and exit
  --dry-run   Preview without credentials or network calls
  --execute   Send one power request; acceptance is not completion
```

## bisec-server call --help

```text
usage: - call [-h] [--path NAME=VALUE] [--query NAME=VALUE]
              [--json-file JSON_FILE] [--dry-run] [--execute]
              OPERATION

positional arguments:
  OPERATION

options:
  -h, --help            show this help message and exit
  --path NAME=VALUE     Path parameter; repeat as needed
  --query NAME=VALUE    Query parameter; repeat as needed
  --json-file JSON_FILE
                        UTF-8 JSON request body; no credentials on command
                        line
  --dry-run             Preview any operation without network calls
  --execute             Allow a mutating HTTP operation; no automatic retry
```
