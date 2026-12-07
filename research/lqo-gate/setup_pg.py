#!/usr/bin/env python3
"""Create/recreate the isolated PostgreSQL TPC-H pilot container and load data.

Requires a local postgres:16-alpine image and Docker Desktop running. Only the
container named by --container is removed; no other containers or volumes are
modified.
"""
import argparse
import subprocess
import time
from pathlib import Path

HERE = Path(__file__).resolve().parent
DATA = HERE / "results" / "pgdata"
TABLES = ("region", "nation", "part", "supplier", "partsupp", "customer", "orders", "lineitem")

DDL = """
CREATE TABLE region(r_regionkey int, r_name varchar(25), r_comment varchar(152));
CREATE TABLE nation(n_nationkey int, n_name varchar(25), n_regionkey int, n_comment varchar(152));
CREATE TABLE part(p_partkey int, p_name varchar(55), p_mfgr varchar(25), p_brand varchar(10), p_type varchar(25), p_size int, p_container varchar(10), p_retailprice numeric(15,2), p_comment varchar(23));
CREATE TABLE supplier(s_suppkey int, s_name varchar(25), s_address varchar(40), s_nationkey int, s_phone varchar(15), s_acctbal numeric(15,2), s_comment varchar(101));
CREATE TABLE partsupp(ps_partkey int, ps_suppkey int, ps_availqty int, ps_supplycost numeric(15,2), ps_comment varchar(199));
CREATE TABLE customer(c_custkey int, c_name varchar(25), c_address varchar(40), c_nationkey int, c_phone varchar(15), c_acctbal numeric(15,2), c_mktsegment varchar(10), c_comment varchar(117));
CREATE TABLE orders(o_orderkey bigint, o_custkey int, o_orderstatus varchar(1), o_totalprice numeric(15,2), o_orderdate date, o_orderpriority varchar(15), o_clerk varchar(15), o_shippriority int, o_comment varchar(79));
CREATE TABLE lineitem(l_orderkey bigint, l_partkey int, l_suppkey int, l_linenumber int, l_quantity numeric(15,2), l_extendedprice numeric(15,2), l_discount numeric(15,2), l_tax numeric(15,2), l_returnflag varchar(1), l_linestatus varchar(1), l_shipdate date, l_commitdate date, l_receiptdate date, l_shipinstruct varchar(25), l_shipmode varchar(10), l_comment varchar(44));
ALTER TABLE region ADD PRIMARY KEY (r_regionkey);
ALTER TABLE nation ADD PRIMARY KEY (n_nationkey);
ALTER TABLE part ADD PRIMARY KEY (p_partkey);
ALTER TABLE supplier ADD PRIMARY KEY (s_suppkey);
ALTER TABLE partsupp ADD PRIMARY KEY (ps_partkey, ps_suppkey);
ALTER TABLE customer ADD PRIMARY KEY (c_custkey);
ALTER TABLE orders ADD PRIMARY KEY (o_orderkey);
ALTER TABLE lineitem ADD PRIMARY KEY (l_orderkey, l_linenumber);
CREATE INDEX idx_nation_region ON nation(n_regionkey);
CREATE INDEX idx_supplier_nation ON supplier(s_nationkey);
CREATE INDEX idx_partsupp_part ON partsupp(ps_partkey);
CREATE INDEX idx_partsupp_supp ON partsupp(ps_suppkey);
CREATE INDEX idx_customer_nation ON customer(c_nationkey);
CREATE INDEX idx_orders_cust ON orders(o_custkey);
CREATE INDEX idx_orders_date ON orders(o_orderdate);
CREATE INDEX idx_lineitem_order ON lineitem(l_orderkey);
CREATE INDEX idx_lineitem_part ON lineitem(l_partkey);
CREATE INDEX idx_lineitem_supp ON lineitem(l_suppkey);
CREATE INDEX idx_lineitem_shipdate ON lineitem(l_shipdate);
"""


def run(args, *, input_bytes=None, check=True, capture=True):
    return subprocess.run(args, input=input_bytes, check=check,
                          capture_output=capture, timeout=300)


def wait_ready(container, timeout=90):
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        result = run(["docker", "exec", container, "pg_isready", "-U", "postgres"], check=False)
        if result.returncode == 0:
            return
        time.sleep(1)
    raise TimeoutError(f"PostgreSQL container {container} did not become ready")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--container", default="lqo-pg")
    parser.add_argument("--image", default="postgres:16-alpine")
    parser.add_argument("--port", type=int, default=55432)
    parser.add_argument("--password", default="lqo-pilot")
    parser.add_argument("--force", action="store_true", help="remove only the named pilot container first")
    args = parser.parse_args()

    if not (DATA / "sf002" / "lineitem.csv").is_file() or not (DATA / "sf005" / "lineitem.csv").is_file():
        raise SystemExit(f"TPC-H CSVs missing under {DATA}; generate them with run_pilot.py first")
    if args.force:
        run(["docker", "rm", "-f", args.container], check=False)
    run(["docker", "run", "-d", "--name", args.container,
         "-e", f"POSTGRES_PASSWORD={args.password}",
         "-e", "POSTGRES_DB=postgres",
         "-p", f"{args.port}:5432", args.image])
    wait_ready(args.container)

    for scale_tag, db in (("sf002", "tpch_s002"), ("sf005", "tpch_s005")):
        run(["docker", "exec", args.container, "psql", "-U", "postgres", "-d", "postgres",
             "-v", "ON_ERROR_STOP=1", "-c", f"DROP DATABASE IF EXISTS {db}"])
        run(["docker", "exec", args.container, "psql", "-U", "postgres", "-d", "postgres",
             "-v", "ON_ERROR_STOP=1", "-c", f"CREATE DATABASE {db}"])
        run(["docker", "exec", args.container, "psql", "-U", "postgres", "-d", db,
             "-v", "ON_ERROR_STOP=1", "-c", DDL])
        for table in TABLES:
            source = DATA / scale_tag / f"{table}.csv"
            with source.open("rb") as handle:
                run(["docker", "exec", "-i", args.container, "psql", "-U", "postgres", "-d", db,
                     "-v", "ON_ERROR_STOP=1", "-c",
                     f"COPY {table} FROM STDIN WITH (FORMAT csv, HEADER true)"],
                    input_bytes=handle.read())
        run(["docker", "exec", args.container, "psql", "-U", "postgres", "-d", db,
             "-v", "ON_ERROR_STOP=1", "-c", "ANALYZE"])
        count = run(["docker", "exec", args.container, "psql", "-U", "postgres", "-d", db,
                     "-At", "-c", "SELECT count(*) FROM lineitem"], capture=True)
        print(f"{db}: lineitem rows={count.stdout.decode().strip()}")
    print(f"Ready: container={args.container}, port={args.port}, image={args.image}")
    print("Remove it when done: python -I -X utf8 research/lqo-gate/setup_pg.py --container "
          f"{args.container} --force  # only if recreating; use docker rm -f {args.container} to clean up")


if __name__ == "__main__":
    main()
