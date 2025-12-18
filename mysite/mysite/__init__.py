import pymysql

# Django checks MySQLdb.__version__ and wants mysqlclient >= 2.2.1
pymysql.version_info = (2, 2, 1, "final", 0)
pymysql.__version__ = "2.2.1"

pymysql.install_as_MySQLdb()
