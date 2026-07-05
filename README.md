# Weather Web App

이 프로젝트는 Open-Meteo API를 이용해 사용자가 입력한 위치의 오늘 시간별 기온을 조회하고, Matplotlib으로 그래프를 그려 웹 페이지에 표시하는 간단한 Flask 앱입니다.

## 실행 방법

1. 의존성 설치
   ```bash
   cd /Users/alicepark/Desktop/agent_demo
   python3 -m pip install -r requirements.txt
   ```

2. 웹 서버 실행
   ```bash
   cd /Users/alicepark/Desktop/agent_demo
   python3 app.py
   ```

3. 브라우저에서 접속
   - http://127.0.0.1:5000

## 사용 방법

1. 페이지에서 `Latitude`, `Longitude`, `Timezone`을 입력합니다.
2. `불러오기 및 시각화` 버튼을 클릭합니다.
3. 오늘 시간별 기온 그래프가 페이지에 표시됩니다.

## 파일 설명

- `app.py`: Flask 웹 애플리케이션 진입점
- `open_meteo_plot.py`: Open-Meteo API에서 날씨 데이터를 가져오고 그래프를 저장하는 로직
- `templates/index.html`: 웹 폼과 결과 페이지
- `requirements.txt`: 필요한 Python 패키지 목록

## 참고

- 기본값은 서울(37.5665, 126.9780) 기준입니다.
- 필요하면 주소 입력, 강수 확률 표시, 더 예쁘게 꾸민 UI 등으로 확장할 수 있습니다.
