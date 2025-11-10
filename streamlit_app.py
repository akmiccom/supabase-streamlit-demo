import os
import streamlit as st
from supabase import create_client, Client

# ローカル実行時は環境変数に設定しておく or 直書きでも勉強用ならOK
SUPABASE_URL = os.environ.get("SUPABASE_URL")
SUPABASE_ANON_KEY = os.environ.get("SUPABASE_ANON_KEY")

@st.cache_resource
def get_client() -> Client:
    return create_client(SUPABASE_URL, SUPABASE_ANON_KEY)

def main():
    st.title("Supabase × GitHub Actions × Streamlit 最小サンプル")

    supabase = get_client()
    res = supabase.table("demo_data").select("*").order("id", desc=True).limit(20).execute()

    rows = res.data or []
    if not rows:
        st.write("まだデータがありません。GitHub Actions を実行してみてください。")
        return

    for row in rows:
        st.write(f"{row['id']}: {row['message']} ({row['created_at']})")

if __name__ == "__main__":
    main()
