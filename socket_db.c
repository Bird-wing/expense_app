#!/bin/bash
#include

struct sockaddr_in{
	int sockfd;
#AF_INET:IPv4
#SOCK_STREAM:TCP
	sockfd = socket(AF_INET, SOCK_STREAM, 0);
}

#Postgresqlのデフォルトポートは5432

int main(){
	struct sockaddr_in addr;
	addr.sin_family = AF_INET;
	addr.sin_port = htons(5432);
	addr.sin_addr.s_addr = inet_addr("127.0.0.1");

	connect(sockfd, (struct sockaddr *)&addr, sizeof(addr));

###
Python
↓
psycopg2
↓C extension
libpq C言語のposgresqlのライブラリもある。
↓
socket()
connect()
send()
recv()
↓
postgres process


---
Pgconn *conn;
conn = PQconnectdb("dbname=XXX");
PQstatus(conn);
PQfinish(conn)

