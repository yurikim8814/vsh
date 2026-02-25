user_input = input()
query = f"SELECT * FROM users WHERE id={user_input}"
cursor.execute(query)