@echo off
echo 로컬 전용 모드로 메일 발송 앱 실행 (다른 컴퓨터에서 접근 불가)
python -m streamlit run app.py --server.address localhost --server.port 8501
pause