# supabase-streamlit-demo

1. GitHub Actions が Python スクリプトを実行して Supabase にデータを入れる
2. Streamlit が Supabase からそのデータを読む

## 対象のシステム

- github Actions
- supabase
- streamlit

## フォルダ構成

supabase_streamlit_demo/
├─ .github/
│ └─ workflows/
│ └─ supa.yml             # GitHub Actions（毎回これが動いて Supabase に INSERT）
├─ scripts/
│ └─ push_to_supabase.py  # Supabase にサンプルデータを入れる Python
├─ streamlit_app.py       # Supabase から読んで表示する Streamlit アプリ
└─ requirements.txt
