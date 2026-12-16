#runnable pipeline, connect to db, create table, insert data
#sql().show --> Display table
#execute --> change/update table

import duckdb
conn = duckdb.connect('order.duckdb')

#ingest data from csv
conn.execute('''CREATE TABLE IF NOT EXISTS orders AS SELECT * FROM read_csv_auto('data/sample_orders.csv')''')
conn.sql('SELECT * FROM orders').show()

conn.close()