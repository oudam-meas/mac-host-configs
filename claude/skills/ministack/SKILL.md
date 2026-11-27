---
name: ministack
description: Local AWS emulator (ministack.org) — how to run it, how to point the AWS CLI and SDKs at it without ever hitting real AWS by accident, which services were confirmed working on this machine, and the known Lambda executor gap. Use when running AWS services locally, when choosing between MiniStack and LocalStack, or when an `aws` command needs to go somewhere other than a real account.
---

# MiniStack

A local AWS emulator ([ministack.org](https://ministack.org), MIT). One Docker
container, one port, 60+ services. RDS and ElastiCache are not simulated — they
start real `postgres:15-alpine` and `redis:7-alpine` sibling containers on the
host daemon, so `psql` and `redis-cli` connect to them directly.

## Keeping it apart from real AWS

This is the part to get right first. One setting decides where a request goes:
the endpoint. Set it, and the CLI sends the request there. Leave it unset, and
the CLI builds `https://<service>.<region>.amazonaws.com` and calls the real
account.

This machine has real targets. `~/.aws/config` holds a `[default]` profile with
SSO into a live account, and shells here tend to have `AWS_PROFILE=default`
already exported. A forgotten endpoint is a production call, not an error.

What that default points at lives in the host config. Read it when you need it:

```bash
aws configure get sso_account_id --profile default
aws configure get region --profile default
```

`aws configure list` omits the account, so it cannot answer this.

**Use a named profile that carries the endpoint.** In `~/.aws/config`:

```ini
[profile ministack]
region = us-east-1
endpoint_url = http://localhost:4566
output = json
```

In `~/.aws/credentials`:

```ini
[ministack]
aws_access_key_id = test
aws_secret_access_key = test
```

Then every command names its target:

```bash
aws --profile ministack s3 ls
```

Three properties of this, each confirmed by running it:

| Situation | What happens |
| --- | --- |
| `--profile ministack`, no `AWS_*` env vars, `AWS_PROFILE=default` still set | routes to the emulator, `Account: 000000000000` |
| `--profile ministak` (typo) | `The config profile (ministak) could not be found` |
| `test`/`test` credentials sent to the real STS endpoint | `InvalidClientTokenId` |

The typo case is why the profile beats an env file. A missing profile stops the
command. A missing `source ./ministack.env` does not — the shell falls through
to whatever profile was already exported.

The third row is why the fake credentials matter on their own. The two
directions are not symmetric: fake credentials reaching real AWS can do nothing,
while real credentials reaching real AWS can do everything. So the guard belongs
where a mistake is visible, on the profile name you type each time.

**Confirm before destructive work.** `aws --profile ministack sts
get-caller-identity` must return `000000000000`. Any other 12-digit number is a
real account.

An env file (`AWS_ENDPOINT_URL`, `AWS_ACCESS_KEY_ID=test`, …) also works and is
fine for a scratch shell. It is weaker because forgetting to source it fails
open.

## Run

```yaml
# docker-compose.yml
services:
  ministack:
    image: ministackorg/ministack:latest
    container_name: ministack
    ports:
      # Loopback only. Nothing outside this machine can reach the emulator.
      - "127.0.0.1:4566:4566"
    environment:
      PERSIST_STATE: "1"
      S3_PERSIST: "1"
      RDS_PERSIST: "1"
    volumes:
      # RDS and ElastiCache run as sibling containers on the host daemon.
      - /var/run/docker.sock:/var/run/docker.sock
      - ./data/state:/tmp/ministack-state
      - ./data/s3:/tmp/ministack-data/s3
```

```bash
docker compose up -d
curl http://localhost:4566/_ministack/ready
```

Readiness took about one second. State written under `data/` survives
`docker compose up -d` recreating the container — a bucket, an object, a
DynamoDB table and an RDS instance all came back.

## Admin endpoints

| Path | Method | Purpose |
| --- | --- | --- |
| `/_ministack/health` | GET | per-service availability |
| `/_ministack/ready` | GET | readiness probe |
| `/_ministack/reset` | POST | wipe in-memory state |
| `/_ministack/config` | POST | change settings at runtime |
| `/_ministack/ses/messages` | GET | read sent email |

## Confirmed working

Each of these was run end to end, not copied from the docs.

```bash
aws --profile ministack s3 mb s3://my-bucket
aws --profile ministack s3 cp ./file.txt s3://my-bucket/

aws --profile ministack dynamodb create-table --table-name notes \
  --attribute-definitions AttributeName=id,AttributeType=S \
  --key-schema AttributeName=id,KeyType=HASH --billing-mode PAY_PER_REQUEST

aws --profile ministack rds create-db-instance --db-instance-identifier mydb \
  --engine postgres --db-instance-class db.t3.micro --allocated-storage 20 \
  --master-username admin --master-user-password secret

aws --profile ministack elasticache create-cache-cluster --cache-cluster-id my-redis \
  --engine redis --cache-node-type cache.t3.micro --num-cache-nodes 1

aws --profile ministack lambda create-function --function-name echo \
  --runtime python3.11 --handler handler.handler \
  --role arn:aws:iam::000000000000:role/lambda-role --zip-file fileb://fn.zip
aws --profile ministack lambda invoke --function-name echo \
  --payload '{"hello":"world"}' --cli-binary-format raw-in-base64-out out.json
```

RDS reached `available` in about six seconds, ElastiCache in about three. The
Postgres container reported `PostgreSQL 15.19 on aarch64-unknown-linux-musl` and
ran real DDL and DML.

## Gaps found

**`LAMBDA_EXECUTOR=docker` does not work here.** Leave it at the default
`local`, where the handler runs as a subprocess inside the MiniStack container.
Two separate failures, in order:

1. MiniStack unpacks the function into `/tmp/ministack-lambda-extract/<hash>`
   inside its own container, then asks the host daemon to bind-mount that path.
   The host has no such path, so container creation fails with
   `bind source path does not exist`. Adding
   `- /tmp/ministack-lambda-extract:/tmp/ministack-lambda-extract` to the
   compose volumes clears this one.
2. Past that, the runtime container starts but receives an empty handler and
   exits: `Lambda RIE failed: ... (cwd=/var/task, handler=)`, surfaced as
   `Runtime.ExitError`. No further workaround found.

**The sibling containers publish on all interfaces.** Postgres on `:15432` and
Redis on `:16379` bind `0.0.0.0`, even when MiniStack itself is on loopback.
MiniStack chooses this, not the compose file.

## Not tried

- `uvx ministack-mcp`, the MCP server for agent access
- CloudFormation, Terraform, CDK and Pulumi against the emulator
- The Testcontainers modules for Java and Python
