import pymysql
pymysql.version_info = (2, 2, 1, "final", 0)  # evita el error "mysqlclient 2.2.1 or newer is required"
pymysql.install_as_MySQLdb()