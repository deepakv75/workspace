import database as db

# Driver code
if __name__ == "__main__":
    """
    Please enter the necessary information related to the DB at this place. 
    Please change PW and ROOT based on the configuration of your own system. 
    """
    PW = "prithwi@123"  # IMPORTANT! Put your MySQL Terminal password here.
    ROOT = "prithwi"
    DB = "ecommerce_record"  # This is the name of the database we will create in the next step - call it whatever
    # you like.
    LOCALHOST = "localhost"
    connection = db.create_server_connection(LOCALHOST, ROOT, PW)

    # creating the schema in the DB 
    db.create_and_switch_database(connection, DB, DB)

    # Start implementing your task as mentioned in the problem statement 
    # Implement all the test cases and test them by running this file

    # 5 insert operations on the orders table
    
    print(f"",end='\n') 
    orderdata = ((7, "5", "70500", "10", "150"),
                (8, "4", "72500", "12", "250"),
                (9, "3", "73500", "13", "270"),
                (10, "2", "74500", "9", "290"),
                (11, "1", "75500", "8", "390"))

    numbering = ['1st','2nd','3rd','4th','5th']            

    for i in range(0,len(orderdata)):
        print(f"Inserting "+numbering[i]+" order in orders table:.....")
        insertsql = """
            INSERT INTO orders (customer_id, vendor_id, total_value,  order_quantity, reward_point) values (%s, %s, %s, %s, %s)
        """

        db.create_insert_query(connection, insertsql, orderdata[0])


    orderquery = """
        SELECT * FROM orders
    """
    allorderscursor = db.select_query(connection, orderquery)
    print("",end='\n\n')
    print(f"Showing all orders from order table:.......",end='\n\n')
    for row in allorderscursor:
        print(row)

    print(f"",end='\n') 
    print(f"Maximum order value:...",end='\n') 
    ordermaxquery = """
        SELECT max(total_value) as max_order_value from orders
    """
    maxorderscursor = db.select_query(connection, ordermaxquery)
    #for row in allorderscursor:
    print(maxorderscursor.fetchone())

    print(f"Minimum order value:...",end='\n')        
    orderminquery = """
        SELECT min(total_value) as min_order_value from orders
    """
    minorderscursor = db.select_query(connection, orderminquery)
    #for row in allorderscursor:
    print(minorderscursor.fetchone())
    print(f"",end='\n') 
    print(f"AVG order value:...",end='\n')        
    orderavgquery = """
        SELECT avg(total_value) as avg_order_value from orders
    """
    avgorderscursor = db.select_query(connection, orderavgquery)
    #for row in allorderscursor:
    print(avgorderscursor.fetchone())
    print(f"",end='\n') 
    print(f"Orders having order value greater than avarage order value:...",end='\n') 
    ordersgreateravgquery = """
        SELECT * from orders where total_value > (select avg(total_value) from orders)
    """
    ordersgreateravgcursor = db.select_query(connection, ordersgreateravgquery)

    for row in ordersgreateravgcursor:
        print(row)

    print(f"",end='\n') 

    print(f"Inserting data in customer_leaderboard:...",end='\n') 
    db.truncate_table(connection, 'customer_leaderboard')
    ordermaxcustomerquery = """
        SELECT max(`total_value`) as highest_purchase, customer_id, (select user_email from users where user_id = customer_id) as user_email, (select user_name from users where user_id = customer_id) as user_name FROM `orders` group by `customer_id`
    """
    ordermaxcustomercursor = db.select_query(connection, ordermaxcustomerquery)

    
    leaderboard_data = []
    for row in ordermaxcustomercursor:
        data = {}
        data["customer_id"] = row['customer_id']
        data["total_value"] = row['highest_purchase']
        data["customer_name"] = row['user_name']
        data["customer_email"] = row['user_email']
        leaderboard_data.append(tuple(data.values()))
        
    #print(leaderboard_data)
    sql = """
        INSERT INTO customer_leaderboard (customer_id, total_value, customer_name, customer_email) values (%s, %s, %s, %s)
    """

    db.insert_many_records(connection, sql, leaderboard_data)

    leaderboardquery = """
        SELECT * from customer_leaderboard
    """
    leaderboardcursor = db.select_query(connection, leaderboardquery)

    for row in leaderboardcursor:
        print(row)