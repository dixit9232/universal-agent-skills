#!/usr/bin/env bash
# Optional R04 exact-engine tests. Use preinstalled tools only, no sudo, no network.
set -euo pipefail
umask 077
if [[ $(id -u) == 0 ]]; then
  echo 'R04_ENGINE {"engine":"all","status":"NOT RUN","reason":"refuse root execution"}'
  exit 0
fi

run_pg() (
  set -euo pipefail
  local bin
  bin=$(pg_config --bindir 2>/dev/null) || { echo 'R04_ENGINE {"engine":"PostgreSQL","status":"NOT RUN","reason":"pg_config unavailable"}'; exit 0; }
  if [[ ! -x "$bin/initdb" || ! -x "$bin/pg_ctl" || ! -x "$bin/psql" ]]; then
    echo 'R04_ENGINE {"engine":"PostgreSQL","status":"NOT RUN","reason":"server/client binaries unavailable"}'
    exit 0
  fi
  local base
  base=$(mktemp -d /tmp/uas-pg.XXXXXX)
  cleanup() {
    if [[ -f "$base/data/postmaster.pid" ]]; then
      "$bin/pg_ctl" -D "$base/data" -m fast -w stop >/dev/null 2>&1 || true
    fi
    rm -rf -- "$base"
  }
  trap cleanup EXIT
  mkdir "$base/socket"
  timeout 60 "$bin/initdb" -D "$base/data" -A trust -U r04_test --no-locale --encoding=UTF8 >/dev/null
  timeout 60 "$bin/pg_ctl" -D "$base/data" -l "$base/server.log" -o "-h '' -k '$base/socket' -p 55432" -w start >/dev/null
  psql() { timeout 20 "$bin/psql" -X -v ON_ERROR_STOP=1 -h "$base/socket" -p 55432 -U r04_test -d postgres "$@"; }
  local version
  version=$(psql -Atc "SHOW server_version")
  psql -c 'CREATE TABLE items(id int PRIMARY KEY, k int NOT NULL); INSERT INTO items VALUES(1,7),(2,7);'
  if psql -c 'CREATE UNIQUE INDEX CONCURRENTLY ix_items ON items(k);' >"$base/negative.log" 2>&1; then
    echo "Expected duplicate rejection"; exit 1
  fi
  grep -qi 'duplicate' "$base/negative.log"
  local before after
  before=$(psql -Atc "SELECT indisvalid FROM pg_index WHERE indexrelid='ix_items'::regclass")
  [[ "$before" == f ]]
  if psql -c 'BEGIN; CREATE INDEX CONCURRENTLY ix_tx ON items(id); COMMIT;' >"$base/tx.log" 2>&1; then
    echo "Expected transaction restriction"; exit 1
  fi
  grep -qi 'transaction block' "$base/tx.log"
  psql -c 'DROP INDEX CONCURRENTLY ix_items;'
  psql -c 'DELETE FROM items WHERE id=2;'
  psql -c 'CREATE UNIQUE INDEX CONCURRENTLY ix_items ON items(k);'
  after=$(psql -Atc "SELECT indisvalid FROM pg_index WHERE indexrelid='ix_items'::regclass")
  [[ "$after" == t ]]
  [[ $(psql -Atc 'SELECT count(*) FROM items') == 1 ]]
  printf 'R04_ENGINE {"engine":"PostgreSQL","case":"DD-10","status":"PASS","version":"%s","invalid_index_observed":true,"transaction_rejected":true,"recovered_index_valid":true,"scope":"disposable Unix-socket-only cluster"}\n' "$version"
)

run_mysql() (
  set -euo pipefail
  local server
  server=$(command -v mysqld || true)
  if [[ -z "$server" && -x /usr/sbin/mysqld ]]; then server=/usr/sbin/mysqld; fi
  if [[ -z "$server" ]] || ! command -v mysql >/dev/null || ! command -v mysqldump >/dev/null || ! command -v mysqladmin >/dev/null; then
    echo 'R04_ENGINE {"engine":"MySQL","status":"NOT RUN","reason":"server/client/dump tools unavailable"}'
    exit 0
  fi
  local base pid=''
  base=$(mktemp -d /tmp/uas-my.XXXXXX)
  cleanup() {
    if [[ -n "$pid" ]] && kill -0 "$pid" 2>/dev/null; then
      timeout 20 mysqladmin --no-defaults --protocol=SOCKET --socket="$base/mysql.sock" -u root shutdown >/dev/null 2>&1 || kill "$pid" 2>/dev/null || true
      wait "$pid" 2>/dev/null || true
    fi
    rm -rf -- "$base"
  }
  trap cleanup EXIT
  mkdir "$base/data"
  timeout 90 "$server" --no-defaults --initialize-insecure --datadir="$base/data" --log-error="$base/init.log"
  "$server" --no-defaults --datadir="$base/data" --socket="$base/mysql.sock" --skip-networking --mysqlx=OFF --pid-file="$base/mysql.pid" --log-error="$base/server.log" &
  pid=$!
  mysql_local() { timeout 20 mysql --no-defaults --protocol=SOCKET --socket="$base/mysql.sock" -u root --batch --skip-column-names "$@"; }
  local ready=0
  for _ in $(seq 1 30); do
    if mysql_local -e 'SELECT 1' >/dev/null 2>&1; then ready=1; break; fi
    kill -0 "$pid" 2>/dev/null || break
    sleep 1
  done
  [[ "$ready" == 1 ]] || { cat "$base/server.log"; exit 1; }
  local version
  version=$(mysql_local -e 'SELECT VERSION()')
  mysql_local -e 'CREATE DATABASE r04; CREATE DATABASE restored; USE r04; CREATE TABLE items(id INT PRIMARY KEY) ENGINE=InnoDB; INSERT INTO items VALUES(1);'
  timeout 20 mysqldump --no-defaults --protocol=SOCKET --socket="$base/mysql.sock" -u root --single-transaction --set-gtid-purged=OFF --no-tablespaces r04 >"$base/backup.sql"
  mysql_local r04 -e 'START TRANSACTION; INSERT INTO items VALUES(2); CREATE TABLE ddl_effect(id INT PRIMARY KEY) ENGINE=InnoDB; ROLLBACK;'
  [[ $(mysql_local r04 -e 'SELECT COUNT(*) FROM items') == 2 ]]
  [[ $(mysql_local r04 -e "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='r04' AND table_name='ddl_effect'") == 1 ]]
  mysql_local restored <"$base/backup.sql"
  [[ $(mysql_local restored -e 'SELECT id FROM items') == 1 ]]
  [[ $(mysql_local restored -e "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='restored' AND table_name='ddl_effect'") == 0 ]]
  printf 'R04_ENGINE {"engine":"MySQL","case":"DD-09","status":"PASS","version":"%s","implicit_commit_observed":true,"ddl_survived_rollback":true,"restore_verified":true,"scope":"disposable socket-only instance, separate restored schema"}\n' "$version"
)
case "${1:-}" in
  postgresql) run_pg ;;
  mysql) run_mysql ;;
  *) echo 'select postgresql or mysql' >&2; exit 2 ;;
esac
