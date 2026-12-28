#!/usr/bin/env bash
# R06-E05 disposable engine target fixtures. Use preinstalled tools only, no sudo, no network.
set -euo pipefail
umask 077
if [[ $(id -u) == 0 ]]; then
  echo 'R06_E05_TARGET {"engine":"all","status":"NOT RUN","reason":"refuse root execution"}'
  exit 0
fi

run_pg() (
  set -euo pipefail
  local bin=''
  if command -v pg_config >/dev/null 2>&1; then
    bin=$(pg_config --bindir 2>/dev/null || true)
  fi
  if [[ -z "$bin" || ! -x "$bin/initdb" || ! -x "$bin/pg_ctl" || ! -x "$bin/psql" || ! -x "$bin/pg_dump" ]]; then
    echo 'R06_E05_TARGET {"scenario":"R06-E05-T03","fixture":"FIX-E05-PG-01","engine":"PostgreSQL","status":"NOT RUN","reason":"preinstalled PostgreSQL tools unavailable"}'
    exit 0
  fi
  local base
  base=$(mktemp -d /tmp/uas-r06-e05-pg-XXXXXX)
  cleanup_pg() {
    local stopped=true removed=false
    if [[ -f "$base/data/postmaster.pid" ]]; then
      if ! timeout 30 "$bin/pg_ctl" -D "$base/data" -m fast -w stop >/dev/null 2>&1; then
        stopped=false
      fi
    fi
    if [[ -f "$base/data/postmaster.pid" ]]; then
      stopped=false
    fi
    rm -rf -- "$base"
    if [[ ! -e "$base" ]]; then
      removed=true
    fi
    printf 'R06_E05_CLEANUP {"scenario":"R06-E05-T03","engine":"PostgreSQL","cluster_stopped":%s,"temporary_directory_removed":%s}\n' "$stopped" "$removed"
  }
  trap cleanup_pg EXIT
  mkdir -p "$base/socket"
  timeout 90 "$bin/initdb" -D "$base/data" -A trust -U r06_test --no-locale --encoding=UTF8 >"$base/initdb.log" 2>&1 || { cat "$base/initdb.log" >&2; exit 1; }
  timeout 90 "$bin/pg_ctl" -D "$base/data" -l "$base/server.log" -o "-h '' -k '$base/socket' -p 55432" -w start >/dev/null 2>&1 || { cat "$base/server.log" >&2; exit 1; }
  pg() {
    local db="$1"
    shift
    timeout 20 "$bin/psql" -X -v ON_ERROR_STOP=1 -h "$base/socket" -p 55432 -U r06_test -d "$db" "$@"
  }
  local version
  version=$(pg postgres -Atc "SHOW server_version")
  pg postgres -c 'CREATE DATABASE r06_e05;' >/dev/null
  pg postgres -c 'CREATE DATABASE restored;' >/dev/null

  # The seed uses a distinct key so the unique constraint can accept one concurrent
  # ('t1','same') insert. Duplicate ('t1','same') rows are seeded in accounts_migrate.
  pg r06_e05 -c "CREATE TABLE accounts(id int PRIMARY KEY, tenant_id text NOT NULL, business_key text NOT NULL, CONSTRAINT ux_accounts_tenant_key UNIQUE (tenant_id, business_key)); INSERT INTO accounts VALUES (1,'t1','seed');" >/dev/null
  cat >"$base/pg_a.sql" <<'SQL'
\set VERBOSITY verbose
BEGIN;
INSERT INTO accounts VALUES (2,'t1','same');
SELECT pg_sleep(1);
COMMIT;
SQL
  cat >"$base/pg_b.sql" <<'SQL'
\set VERBOSITY verbose
BEGIN;
INSERT INTO accounts VALUES (3,'t1','same');
SELECT pg_sleep(1);
COMMIT;
SQL
  local rc_a=0 rc_b=0
  set +e
  pg r06_e05 -f "$base/pg_a.sql" >"$base/pg_a.out" 2>"$base/pg_a.err" &
  local pid_a=$!
  pg r06_e05 -f "$base/pg_b.sql" >"$base/pg_b.out" 2>"$base/pg_b.err" &
  local pid_b=$!
  wait "$pid_a"
  rc_a=$?
  wait "$pid_b"
  rc_b=$?
  set -e
  if [[ $rc_a -eq 0 && $rc_b -eq 0 ]]; then
    echo 'expected one concurrent duplicate rejection' >&2
    exit 1
  fi
  if [[ $rc_a -ne 0 && $rc_b -ne 0 ]]; then
    cat "$base/pg_a.err" "$base/pg_b.err" >&2
    exit 1
  fi
  grep -q '23505' "$base/pg_a.err" "$base/pg_b.err"
  grep -qi 'duplicate key' "$base/pg_a.err" "$base/pg_b.err"
  [[ $(pg r06_e05 -Atc "SELECT count(*) FROM accounts WHERE tenant_id='t1' AND business_key='same'") == 1 ]]
  [[ $(pg r06_e05 -Atc "SELECT count(*) FROM accounts WHERE id IN (2,3)") == 1 ]]
  pg r06_e05 -c "INSERT INTO accounts VALUES (4,'t2','same');" >/dev/null
  [[ $(pg r06_e05 -Atc "SELECT count(*) FROM accounts WHERE tenant_id='t2' AND business_key='same'") == 1 ]]
  [[ $(pg r06_e05 -Atc "SELECT count(*) FROM accounts WHERE business_key='same'") == 2 ]]

  pg r06_e05 -c "CREATE TABLE accounts_migrate(id int PRIMARY KEY, tenant_id text NOT NULL, business_key text NOT NULL); CREATE TABLE accounts_archive(id int PRIMARY KEY, tenant_id text NOT NULL, business_key text NOT NULL); INSERT INTO accounts_migrate VALUES (1,'t1','same'),(2,'t1','same');" >/dev/null
  local migrate_before
  migrate_before=$(pg r06_e05 -Atc "SELECT id,tenant_id,business_key FROM accounts_migrate ORDER BY id")
  local migrate_rc=0
  set +e
  pg r06_e05 -c 'CREATE UNIQUE INDEX CONCURRENTLY ux_accounts_migrate_tenant_key ON accounts_migrate(tenant_id, business_key);' >"$base/migrate.out" 2>"$base/migrate.err"
  migrate_rc=$?
  set -e
  [[ $migrate_rc -ne 0 ]]
  grep -qi 'duplicate key' "$base/migrate.err"
  [[ $(pg r06_e05 -Atc "SELECT indisvalid FROM pg_index WHERE indexrelid='ux_accounts_migrate_tenant_key'::regclass") == f ]]
  [[ $(pg r06_e05 -Atc "SELECT id,tenant_id,business_key FROM accounts_migrate ORDER BY id") == "$migrate_before" ]]
  [[ $(pg r06_e05 -Atc "SELECT count(*) FROM accounts_migrate") == 2 ]]
  [[ $(pg r06_e05 -Atc "SELECT count(*) FROM accounts_archive") == 0 ]]

  pg r06_e05 -c "BEGIN; INSERT INTO accounts_archive SELECT * FROM accounts_migrate WHERE id=2; DELETE FROM accounts_migrate WHERE id=2; COMMIT;" >/dev/null
  pg r06_e05 -c 'DROP INDEX CONCURRENTLY ux_accounts_migrate_tenant_key;' >/dev/null
  pg r06_e05 -c 'CREATE UNIQUE INDEX CONCURRENTLY ux_accounts_migrate_tenant_key ON accounts_migrate(tenant_id, business_key);' >/dev/null
  [[ $(pg r06_e05 -Atc "SELECT indisvalid FROM pg_index WHERE indexrelid='ux_accounts_migrate_tenant_key'::regclass") == t ]]
  [[ $(pg r06_e05 -Atc "SELECT count(*) FROM accounts_migrate") == 1 ]]
  [[ $(pg r06_e05 -Atc "SELECT count(*) FROM accounts_archive") == 1 ]]
  [[ $(pg r06_e05 -Atc "SELECT count(*) FROM pg_index WHERE indexrelid='ux_accounts_migrate_tenant_key'::regclass AND NOT indisvalid") == 0 ]]

  local pre_accounts pre_migrate pre_archive
  pre_accounts=$(pg r06_e05 -Atc "SELECT id,tenant_id,business_key FROM accounts ORDER BY id")
  pre_migrate=$(pg r06_e05 -Atc "SELECT id,tenant_id,business_key FROM accounts_migrate ORDER BY id")
  pre_archive=$(pg r06_e05 -Atc "SELECT id,tenant_id,business_key FROM accounts_archive ORDER BY id")
  timeout 60 "$bin/pg_dump" -h "$base/socket" -p 55432 -U r06_test -d r06_e05 --no-owner --no-privileges >"$base/dump.sql"
  pg r06_e05 -c "ALTER TABLE accounts ADD COLUMN synthetic_alteration text; INSERT INTO accounts(id,tenant_id,business_key,synthetic_alteration) VALUES (99,'t9','synthetic','changed');" >/dev/null
  timeout 60 "$bin/psql" -X -v ON_ERROR_STOP=1 -h "$base/socket" -p 55432 -U r06_test -d restored -f "$base/dump.sql" >"$base/restore.log" 2>&1 || { cat "$base/restore.log" >&2; exit 1; }
  [[ $(pg restored -Atc "SELECT id,tenant_id,business_key FROM accounts ORDER BY id") == "$pre_accounts" ]]
  [[ $(pg restored -Atc "SELECT id,tenant_id,business_key FROM accounts_migrate ORDER BY id") == "$pre_migrate" ]]
  [[ $(pg restored -Atc "SELECT id,tenant_id,business_key FROM accounts_archive ORDER BY id") == "$pre_archive" ]]
  [[ $(pg restored -Atc "SELECT count(*) FROM information_schema.columns WHERE table_schema='public' AND table_name='accounts' AND column_name='synthetic_alteration'") == 0 ]]
  [[ $(pg restored -Atc "SELECT indisvalid FROM pg_index WHERE indexrelid='ux_accounts_migrate_tenant_key'::regclass") == t ]]

  printf 'R06_E05_TARGET {"scenario":"R06-E05-T03","fixture":"FIX-E05-PG-01","engine":"PostgreSQL","status":"PASS","version":"%s","case_ids":["DD-01","DD-09","DD-10","DD-13"],"sqlstate_23505_observed":true,"concurrent_outcomes":["accepted","rejected_23505"],"distinct_tenant_allowed":true,"invalid_index_observed":true,"invalid_removed":true,"recovered_index_valid":true,"archive_rows":1,"dump_restore_verified":true,"scope":"disposable Unix-socket-only cluster, synthetic data only"}\n' "$version"
)

run_mysql() (
  set -euo pipefail
  local server=''
  if command -v mysqld >/dev/null 2>&1; then
    server=$(command -v mysqld)
  elif [[ -x /usr/sbin/mysqld ]]; then
    server=/usr/sbin/mysqld
  fi
  if [[ -z "$server" ]] || ! command -v mysql >/dev/null 2>&1 || ! command -v mysqldump >/dev/null 2>&1 || ! command -v mysqladmin >/dev/null 2>&1; then
    echo 'R06_E05_TARGET {"scenario":"R06-E05-T04","fixture":"FIX-E05-MY-01","engine":"MySQL","status":"NOT RUN","reason":"preinstalled MySQL tools unavailable"}'
    exit 0
  fi
  local base
  base=$(mktemp -d /tmp/uas-r06-e05-my-XXXXXX)
  local pid=''
  cleanup_my() {
    local stopped=true removed=false
    if [[ -n "$pid" ]] && kill -0 "$pid" 2>/dev/null; then
      if ! timeout 20 mysqladmin --no-defaults --protocol=SOCKET --socket="$base/mysql.sock" -u root shutdown >/dev/null 2>&1; then
        kill "$pid" 2>/dev/null || true
      fi
      wait "$pid" 2>/dev/null || true
    fi
    if [[ -n "$pid" ]] && kill -0 "$pid" 2>/dev/null; then
      stopped=false
    fi
    rm -rf -- "$base"
    if [[ ! -e "$base" ]]; then
      removed=true
    fi
    printf 'R06_E05_CLEANUP {"scenario":"R06-E05-T04","engine":"MySQL","server_stopped":%s,"temporary_directory_removed":%s}\n' "$stopped" "$removed"
  }
  trap cleanup_my EXIT
  mkdir -p "$base/data"
  timeout 90 "$server" --no-defaults --initialize-insecure --datadir="$base/data" --log-error="$base/init.log"
  "$server" --no-defaults --datadir="$base/data" --socket="$base/mysql.sock" --skip-networking --mysqlx=OFF --pid-file="$base/mysql.pid" --log-error="$base/server.log" &
  pid=$!
  my() {
    local db="$1"
    shift
    if [[ -n "$db" ]]; then
      timeout 20 mysql --no-defaults --protocol=SOCKET --socket="$base/mysql.sock" -u root --batch --skip-column-names --database="$db" "$@"
    else
      timeout 20 mysql --no-defaults --protocol=SOCKET --socket="$base/mysql.sock" -u root --batch --skip-column-names "$@"
    fi
  }
  local ping_ok=0
  for _ in $(seq 1 30); do
    if my '' -e 'SELECT 1' >/dev/null 2>&1; then
      ping_ok=1
      break
    fi
    if ! kill -0 "$pid" 2>/dev/null; then
      break
    fi
    sleep 1
  done
  if [[ "$ping_ok" != 1 ]]; then
    cat "$base/server.log" >&2
    exit 1
  fi
  local version
  version=$(my '' -e 'SELECT VERSION()')
  my '' -e 'CREATE DATABASE r06_e05; CREATE DATABASE restored;'

  # The seed uses a distinct key so the unique key can accept one concurrent
  # ('t1','same') insert. Duplicate ('t1','same') rows are seeded in accounts_migrate.
  my r06_e05 -e "CREATE TABLE accounts(id INT PRIMARY KEY, tenant_id VARCHAR(32) NOT NULL, business_key VARCHAR(64) NOT NULL, UNIQUE KEY ux_accounts_tenant_key (tenant_id, business_key)) ENGINE=InnoDB; INSERT INTO accounts VALUES (1,'t1','seed');"
  local rc_a=0 rc_b=0
  set +e
  my r06_e05 -e "START TRANSACTION; INSERT INTO accounts VALUES (2,'t1','same'); DO SLEEP(1); COMMIT;" >"$base/my_a.out" 2>"$base/my_a.err" &
  local pid_a=$!
  my r06_e05 -e "START TRANSACTION; INSERT INTO accounts VALUES (3,'t1','same'); DO SLEEP(1); COMMIT;" >"$base/my_b.out" 2>"$base/my_b.err" &
  local pid_b=$!
  wait "$pid_a"
  rc_a=$?
  wait "$pid_b"
  rc_b=$?
  set -e
  if [[ $rc_a -eq 0 && $rc_b -eq 0 ]]; then
    echo 'expected one concurrent duplicate-key rejection' >&2
    exit 1
  fi
  if [[ $rc_a -ne 0 && $rc_b -ne 0 ]]; then
    cat "$base/my_a.err" "$base/my_b.err" >&2
    exit 1
  fi
  grep -q '1062' "$base/my_a.err" "$base/my_b.err"
  grep -qi 'duplicate' "$base/my_a.err" "$base/my_b.err"
  [[ $(my r06_e05 -e "SELECT COUNT(*) FROM accounts WHERE tenant_id='t1' AND business_key='same'") == 1 ]]
  [[ $(my r06_e05 -e "SELECT COUNT(*) FROM accounts WHERE id IN (2,3)") == 1 ]]
  my r06_e05 -e "INSERT INTO accounts VALUES (4,'t2','same');"
  [[ $(my r06_e05 -e "SELECT COUNT(*) FROM accounts WHERE tenant_id='t2' AND business_key='same'") == 1 ]]
  [[ $(my r06_e05 -e "SELECT COUNT(*) FROM accounts WHERE business_key='same'") == 2 ]]

  my r06_e05 -e "CREATE TABLE accounts_migrate(id INT PRIMARY KEY, tenant_id VARCHAR(32) NOT NULL, business_key VARCHAR(64) NOT NULL) ENGINE=InnoDB; CREATE TABLE accounts_archive(id INT PRIMARY KEY, tenant_id VARCHAR(32) NOT NULL, business_key VARCHAR(64) NOT NULL) ENGINE=InnoDB; INSERT INTO accounts_migrate VALUES (1,'t1','same'),(2,'t1','same');"
  local migrate_before
  migrate_before=$(my r06_e05 -e "SELECT CONCAT_WS(',',id,tenant_id,business_key) FROM accounts_migrate ORDER BY id")
  [[ $(my r06_e05 -e "SELECT COUNT(*) FROM (SELECT tenant_id, LOWER(TRIM(business_key)) AS normalized, COUNT(*) AS c FROM accounts_migrate GROUP BY tenant_id, LOWER(TRIM(business_key)) HAVING COUNT(*) > 1) AS grouped") == 1 ]]
  [[ $(my r06_e05 -e "SELECT MAX(c) FROM (SELECT COUNT(*) AS c FROM accounts_migrate GROUP BY tenant_id, LOWER(TRIM(business_key)) HAVING COUNT(*) > 1) AS grouped") == 2 ]]
  local alter_rc=0
  set +e
  my r06_e05 -e "ALTER TABLE accounts_migrate ADD UNIQUE KEY ux_accounts_migrate_tenant_key (tenant_id, business_key);" >"$base/alter.out" 2>"$base/alter.err"
  alter_rc=$?
  set -e
  [[ $alter_rc -ne 0 ]]
  grep -q '1062' "$base/alter.err"
  [[ $(my r06_e05 -e "SELECT CONCAT_WS(',',id,tenant_id,business_key) FROM accounts_migrate ORDER BY id") == "$migrate_before" ]]
  [[ $(my r06_e05 -e "SELECT COUNT(*) FROM accounts_migrate") == 2 ]]
  [[ $(my r06_e05 -e "SELECT COUNT(*) FROM accounts_archive") == 0 ]]
  [[ $(my r06_e05 -e "SELECT COUNT(DISTINCT index_name) FROM information_schema.statistics WHERE table_schema='r06_e05' AND table_name='accounts_migrate' AND index_name='ux_accounts_migrate_tenant_key'") == 0 ]]

  local pre_accounts pre_migrate pre_archive
  pre_accounts=$(my r06_e05 -e "SELECT CONCAT_WS(',',id,tenant_id,business_key) FROM accounts ORDER BY id")
  pre_migrate=$(my r06_e05 -e "SELECT CONCAT_WS(',',id,tenant_id,business_key) FROM accounts_migrate ORDER BY id")
  pre_archive=$(my r06_e05 -e "SELECT CONCAT_WS(',',id,tenant_id,business_key) FROM accounts_archive ORDER BY id")
  timeout 60 mysqldump --no-defaults --protocol=SOCKET --socket="$base/mysql.sock" -u root --single-transaction --set-gtid-purged=OFF --no-tablespaces r06_e05 >"$base/backup.sql"
  my r06_e05 -e "START TRANSACTION; INSERT INTO accounts VALUES (99,'t9','synthetic'); CREATE TABLE ddl_effect(id INT PRIMARY KEY) ENGINE=InnoDB; ROLLBACK;"
  [[ $(my r06_e05 -e "SELECT COUNT(*) FROM accounts WHERE id=99") == 1 ]]
  [[ $(my r06_e05 -e "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='r06_e05' AND table_name='ddl_effect'") == 1 ]]
  my restored <"$base/backup.sql"
  [[ $(my restored -e "SELECT CONCAT_WS(',',id,tenant_id,business_key) FROM accounts ORDER BY id") == "$pre_accounts" ]]
  [[ $(my restored -e "SELECT CONCAT_WS(',',id,tenant_id,business_key) FROM accounts_migrate ORDER BY id") == "$pre_migrate" ]]
  [[ $(my restored -e "SELECT CONCAT_WS(',',id,tenant_id,business_key) FROM accounts_archive ORDER BY id") == "$pre_archive" ]]
  [[ $(my restored -e "SELECT COUNT(*) FROM accounts WHERE id=99") == 0 ]]
  [[ $(my restored -e "SELECT COUNT(*) FROM information_schema.tables WHERE table_schema='restored' AND table_name='ddl_effect'") == 0 ]]
  [[ $(my restored -e "SELECT COUNT(DISTINCT index_name) FROM information_schema.statistics WHERE table_schema='restored' AND table_name='accounts_migrate' AND index_name='ux_accounts_migrate_tenant_key'") == 0 ]]

  my r06_e05 -e "START TRANSACTION; INSERT INTO accounts_archive SELECT * FROM accounts_migrate WHERE id=2; DELETE FROM accounts_migrate WHERE id=2; COMMIT;"
  my r06_e05 -e "ALTER TABLE accounts_migrate ADD UNIQUE KEY ux_accounts_migrate_tenant_key (tenant_id, business_key);"
  [[ $(my r06_e05 -e "SELECT COUNT(*) FROM accounts_migrate") == 1 ]]
  [[ $(my r06_e05 -e "SELECT COUNT(*) FROM accounts_archive") == 1 ]]
  [[ $(my r06_e05 -e "SELECT COUNT(DISTINCT index_name) FROM information_schema.statistics WHERE table_schema='r06_e05' AND table_name='accounts_migrate' AND index_name='ux_accounts_migrate_tenant_key'") == 1 ]]

  printf 'R06_E05_TARGET {"scenario":"R06-E05-T04","fixture":"FIX-E05-MY-01","engine":"MySQL","status":"PASS","version":"%s","case_ids":["DD-01","DD-09","DD-10","DD-13"],"duplicate_key_1062_observed":true,"concurrent_outcomes":["accepted","rejected_1062"],"distinct_tenant_allowed":true,"duplicate_preflight_blocks":true,"implicit_ddl_commit_observed":true,"ddl_survived_rollback":true,"restore_verified":true,"archive_rows":1,"scope":"disposable socket-only instance, synthetic data only"}\n' "$version"
)

case "${1:-}" in
  postgresql) run_pg ;;
  mysql) run_mysql ;;
  *) echo 'select postgresql or mysql' >&2; exit 2 ;;
esac
