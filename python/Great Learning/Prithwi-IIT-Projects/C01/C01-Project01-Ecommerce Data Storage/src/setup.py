import csv
import database as db

PW = "prithwi@123"  # IMPORTANT! Put your MySQL Terminal password here.
ROOT = "prithwi"
DB = "ecommerce_record"  # This is the name of the database we will create in the next step - call it whatever you like.
LOCALHOST = "localhost"  # considering you have installed MySQL server on your computer

RELATIVE_CONFIG_PATH = '../config/'

USER = 'users'
PRODUCTS = 'products'
ORDER = 'orders'

connection = db.create_server_connection(LOCALHOST, ROOT, PW)
# creating the schema in the DB
print(f"Droping existing database:.....")
db.drop_database(connection, DB)
db.create_and_switch_database(connection, DB, DB)

# Create the tables through python code here
# if you have created the table in UI, then no need to define the table structure
# If you are using python to create the tables, call the relevant query to complete the creation
print(f"Creating users table:.....")
usersql = '''
    CREATE TABLE IF NOT EXISTS `ecommerce_record`.`users` (
    `user_id` VARCHAR(10) NOT NULL,
    `user_email` VARCHAR(45) NOT NULL,
    `user_name` VARCHAR(45) NOT NULL,
    `user_password` VARCHAR(45) NOT NULL,
    `user_address` VARCHAR(45) NULL DEFAULT NULL,
    `is_vendor` TINYINT(1) NULL DEFAULT NULL,
    PRIMARY KEY (`user_id`))
    ENGINE = InnoDB
    DEFAULT CHARACTER SET = utf8mb4
    COLLATE = utf8mb4_0900_ai_ci;
'''
db.create_table(connection, usersql)

print(f"Creating orders table:.....")
ordersql = '''
    CREATE TABLE IF NOT EXISTS `ecommerce_record`.`orders` (
    `order_id` INT NOT NULL AUTO_INCREMENT,
    `total_value` DOUBLE NOT NULL,
    `customer_id` VARCHAR(10) NOT NULL,
    `vendor_id` VARCHAR(10) NOT NULL,
    `order_quantity` INT NOT NULL,
    `reward_point` INT NOT NULL,
    PRIMARY KEY (`order_id`),
    INDEX `fk_orders_1_idx` (`customer_id` ASC) VISIBLE,
    INDEX `fk_orders_2_idx` (`vendor_id` ASC) VISIBLE,
    CONSTRAINT `fk_orders_1`
        FOREIGN KEY (`customer_id`)
        REFERENCES `ecommerce_record`.`users` (`user_id`)
        ON DELETE RESTRICT
        ON UPDATE RESTRICT,
    CONSTRAINT `fk_orders_2`
        FOREIGN KEY (`vendor_id`)
        REFERENCES `ecommerce_record`.`users` (`user_id`))
    ENGINE = InnoDB
    DEFAULT CHARACTER SET = utf8mb4
    COLLATE = utf8mb4_0900_ai_ci;
'''
db.create_table(connection, ordersql)

print(f"Creating products table:.....")
productsql = '''
    CREATE TABLE IF NOT EXISTS `ecommerce_record`.`products` (
    `product_id` VARCHAR(45) NOT NULL,
    `product_name` VARCHAR(45) NOT NULL,
    `product_description` VARCHAR(100) NOT NULL,
    `vendor_id` VARCHAR(10) NOT NULL,
    `product_price` DOUBLE NOT NULL,
    `emi_available` VARCHAR(10) NOT NULL,
    PRIMARY KEY (`product_id`),
    INDEX `fk_products_1_idx` (`vendor_id` ASC) VISIBLE,
    CONSTRAINT `fk_products_1`
        FOREIGN KEY (`vendor_id`)
        REFERENCES `ecommerce_record`.`users` (`user_id`))
    ENGINE = InnoDB
    DEFAULT CHARACTER SET = utf8mb4
    COLLATE = utf8mb4_0900_ai_ci;
'''

db.create_table(connection, productsql)

print(f"Creating customer_leaderboard table:.....")
leaderboardsql = '''
    CREATE TABLE IF NOT EXISTS `ecommerce_record`.`customer_leaderboard` (
    `customer_id` VARCHAR(10) NOT NULL,
    `total_value` DOUBLE NOT NULL,
    `customer_name` VARCHAR(50) NOT NULL,
    `customer_email` VARCHAR(50) NOT NULL,
    INDEX `fk_customer_leaderboard_1` (`customer_id` ASC) VISIBLE,
    PRIMARY KEY (`customer_id`),
    CONSTRAINT `fk_customer_leaderboard_1`
        FOREIGN KEY (`customer_id`)
        REFERENCES `ecommerce_record`.`users` (`user_id`))
    ENGINE = InnoDB
    DEFAULT CHARACTER SET = utf8mb4
    COLLATE = utf8mb4_0900_ai_ci;
'''

db.create_table(connection, leaderboardsql)

print(f"Populating users table:.....")
with open(RELATIVE_CONFIG_PATH + USER + '.csv', 'r') as f:
    val = []
    data = csv.reader(f)
    for row in data:
        val.append(tuple(row))
    val.pop(0)
    """
    Here we have accessed the file data and saved into the val data struture, which list of tuples. 
    Now you should call appropriate method to perform the insert operation in the database. 
    """

    sql = """
        INSERT INTO users (user_id,	user_email,	user_name,	user_password, user_address, is_vendor) values (%s, %s, %s, %s, %s, %s)
    """

    db.insert_many_records(connection, sql, val)

print(f"Populating products table:.....")
with open(RELATIVE_CONFIG_PATH + PRODUCTS + '.csv', 'r') as f:
    val = []
    data = csv.reader(f)
    for row in data:
        val.append(tuple(row))
    val.pop(0)
    """
    Here we have accessed the file data and saved into the val data struture, which list of tuples. 
    Now you should call appropriate method to perform the insert operation in the database. 
    """
    sql = """
        INSERT INTO products (product_id, product_name, product_price, product_description, vendor_id, emi_available) values (%s, %s, %s, %s, %s, %s)
    """

    db.insert_many_records(connection, sql, val)

print(f"Populating orders table:.....")
with open(RELATIVE_CONFIG_PATH + ORDER + '.csv', 'r') as f:
    val = []
    data = csv.reader(f)
    for row in data:
        val.append(tuple(row))

    val.pop(0)
    """
    Here we have accessed the file data and saved into the val data struture, which list of tuples. 
    Now you should call appropriate method to perform the insert operation in the database. 
    """

    sql = """
        INSERT INTO orders (order_id, customer_id, vendor_id, total_value,  order_quantity, reward_point) values (%s, %s, %s, %s, %s, %s)
    """

    db.insert_many_records(connection, sql, val)