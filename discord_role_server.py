import pandas as pd
import argparse
import psycopg2
from datetime import datetime

def parse_arguments():
    parser = argparse.ArgumentParser(description="Connect to a PostgreSQL database")
    parser.add_argument("port", type=str, help="Port number to connect to the database")
    parser.add_argument("host", type=str, help="Connect to database host")
    parser.add_argument("database", type=str)
    parser.add_argument("user", type=str)
    parser.add_argument("password", type=str)

    return parser.parse_args()

def db_connect(args):

    try:
        conn = psycopg2.connect(
            host=args.host,
            database=args.database,
            user=args.user,
            password=args.password,
            port=args.port
        )

        server_user_roles = pd.read_sql("SELECT * FROM server_user_roles", conn)
        server_users = pd.read_sql("SELECT * FROM server_users", conn)
        conn.close()

        print("Connected to database")

        return server_user_roles, server_users
    
    except (Exception, psycopg2.Error) as error:
        print("Error while connecting to PostgreSQL", error)
        return None
    
def process_discord_roles(server_user_roles, server_users, roles):

    try:
        for role_type, role_names in roles.items():
            role_df = server_user_roles[server_user_roles["role_name"].isin(role_names)]
            role_df = role_df.rename(columns={"discord_role_id": f"{role_type}_role_id", "role_name": f"{role_type}"})

            if role_type == "gender":
                role_estimated_user_data = server_users.merge(role_df, how="left", on="discord_user_id")
            else:
                role_estimated_user_data = role_estimated_user_data.merge(role_df, how="left", on="discord_user_id")
            
            print("Successfully connected discord roles")
    except:
        print("Failed to connect discord roles")

    update_age_if_needed(role_estimated_user_data)

    return role_estimated_user_data

def update_age_if_needed(df):

    try:

        current_year = datetime.today().year

        for _, row in df.iterrows():
            year_role_created = row["role_added"].year

            updated_age_diff = current_year - year_role_created 

            row["age_if_true"] = int(row["age_if_true"]) + updated_age_diff

        print("Sucessfully updated ages if needed")
    except:
        print("Failed to update ages")
        
    return df

def cleanup_data(df):

    try:

        active_roles = df[df["role_deleted"].isna()]

        df = active_roles.drop(columns=["discord_server_id", "classification", "role_added", "role_deleted", "age"]).rename(columns={"age_if_true": "age"})
        df = df[['discord_user_id'] + sorted(df.columns[1:])]
        
        print("Sucessfully cleaned up data")
    except:
        print("Failed to cleanup data")
    
    return df

def main():

    args = parse_arguments()

    server_user_roles, server_users = db_connect(args)

    roles = {
        "gender": ["Male", "Female"],
        "location": ["USA", "Canada", "UK"],
        "age": ["Under 18", "25+", "21+", "18-20", "30+"]
    }

    df = process_discord_roles(server_user_roles, server_users, roles)

    final_data = cleanup_data(df)

    final_data.to_csv("role_estimated_user_data.csv", index=False)

    print("Sucessfully exported data")

if __name__ == "__main__":
    main()