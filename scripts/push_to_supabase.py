import os
from datetime import datetime
from supabase import create_client, Client

def main():
    url = os.environ["SUPABASE_URL"]
    key = os.environ["SUPABASE_SERVICE_ROLE_KEY"]  # Secret から
    supabase: Client = create_client(url, key)

    # 勉強用：毎回シンプルなメッセージを1行INSERT
    message = f"Hello from GitHub Actions at {datetime.utcnow().isoformat()}"

    supabase.table("demo_data").insert({"message": message}).execute()
    print("Inserted:", message)

if __name__ == "__main__":
    main()
