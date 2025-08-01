# 퀀트AI - AI 기반 금융 분석 플랫폼

## 프로젝트 개요

퀀트AI는 실시간 주가 확인, 포트폴리오 관리, AI 기반 투자 분석을 제공하는 종합적인 금융 웹 애플리케이션입니다. 사용자 친화적인 인터페이스와 고급 AI 분석 기능을 통해 스마트한 투자 결정을 지원합니다.

## 주요 기능

### 홈 화면
- **시장 개요**: KOSPI, KOSDAQ, NASDAQ, S&P 500, 환율, 금 가격 등 주요 지표
- **관심 종목**: 사용자 관심 종목들의 실시간 가격 및 변동률
- **급등주 TOP 5**: 거래량 급증 및 뉴스 이슈 기반 인기 종목
- **주요 뉴스**: AI 요약된 경제/주식 뉴스
- **AI 투자 아이디어**: LLM 기반 종목 추천 및 투자 전략

### 포트폴리오 관리
- **총 자산 현황**: 총 평가금액, 수익률, 예수금 현황
- **보유 종목 리스트**: 종목별 상세 정보 및 손익 분석
- **자산 구성 비율**: 섹터별, 자산군별 비율 시각화
- **투자 성과 요약**: 일/주/월간 수익률 및 벤치마크 대비 성과
- **리스크 진단**: 포트폴리오 Health Score 및 리밸런싱 추천
- **배당/세금 정보**: 배당 수익 요약 및 예상 세금 계산
- **투자 메모**: 목표가 설정 및 알림 기능

### AI 에이전트
- **일일 AI 리포트**: 헤드라인 카드와 키워드 태그
- **AI 애널리스트 의견**: 3명의 전문 애널리스트 분석 (거시경제, 기술적, 섹터/기업)
- **AI 트레이더 전략**: 포트폴리오 구성/리밸런싱 제안 및 수익률/리스크 지수
- **AI 리스크 관리**: 3명의 리스크 전문가 의견 및 토론 요약
- **최종 협의안**: 조정된 결론 및 포트폴리오 반영 기능
- **사용자 피드백**: 수용/부분수용/의견수정 요청 및 AI 챗봇 인터랙션

### AI 챗봇
- 실시간 투자 상담
- 주식 추천 및 포트폴리오 분석
- 투자 전략 및 리스크 관리 조언
- 빠른 응답을 위한 퀵 리플라이

### 개인페이지
- **사용자 정보**: 이름, 가입일, 멤버십 등급, 투자 성향
- **포트폴리오 요약**: 총 투자 자산, 수익률, 최근 수익 현황
- **AI 투자 성향 분석**: AI 분석 리포트, 리스크 수준, 성과 피드백
- **목표 설정**: 투자 목표 설정 및 진행률 시각화
- **AI 추천 내역**: AI 에이전트로부터 받은 최근 추천 내역
- **관심 종목 및 매매 이력**: 관심 종목 목록, 최근 매매 이력
- **칭호 시스템**: 투자 습관 우수자에게 부여되는 칭호
- **알림 설정**: 뉴스, 포트폴리오, AI 추천, 시장 경고 알림
- **계정 관리**: 이메일/비밀번호 변경, 계좌 연동, 테마/언어 설정
- **앱/서비스 설정**: 버전 정보, 이용약관, 고객센터, 로그아웃

## 기술 스택

### 백엔드
- **프레임워크**: FastAPI (Python)
- **데이터베이스**: SQLAlchemy, Alembic
- **인증**: JWT, HTTPBearer
- **API 문서**: 자동 생성 (Swagger/OpenAPI)

### 프론트엔드
- **프레임워크**: React 18
- **언어**: TypeScript
- **스타일링**: Styled Components
- **라우팅**: React Router DOM
- **HTTP 클라이언트**: Axios

## 설치 및 실행

### 1. 환경 설정
```bash
# 가상환경 생성 및 활성화
python3 -m venv venv
source venv/bin/activate  # macOS/Linux
# 또는
venv\Scripts\activate  # Windows
```

### 2. 백엔드 설정
```bash
cd backend
pip install fastapi uvicorn sqlalchemy alembic python-multipart python-jose[cryptography] passlib[bcrypt] python-dotenv
python main.py
```

### 3. 프론트엔드 설정
```bash
cd frontend/quant-ai-frontend
npm install
npm start
```

## 사용 방법

1. **홈 화면**: 메인 페이지에서 시장 동향 및 관심 종목 확인
2. **포트폴리오**: 포트폴리오 페이지에서 보유 주식 현황 확인 및 관리
3. **AI 분석**: AI 에이전트 페이지에서 주식 심볼 입력하여 종합적인 AI 분석 결과 확인
4. **AI 챗봇**: 챗봇 페이지에서 투자 관련 질문 및 상담
5. **개인정보**: 개인페이지에서 프로필 정보 수정 및 설정 관리

## API 엔드포인트

### 홈 화면
- `GET /api/home/market-overview` - 시장 개요 데이터
- `GET /api/home/watchlist` - 관심 종목 데이터
- `GET /api/home/hot-stocks` - 급등주 데이터
- `GET /api/home/news` - 뉴스 데이터
- `GET /api/home/ai-recommendations` - AI 추천 데이터

### 주가
- `GET /api/stocks` - 전체 주가 데이터
- `GET /api/stocks/{symbol}` - 특정 주식 데이터

### 포트폴리오
- `GET /api/portfolio/{user_id}` - 사용자 포트폴리오 전체 데이터
- `GET /api/portfolio/{user_id}/summary` - 포트폴리오 요약 정보
- `GET /api/portfolio/{user_id}/performance` - 포트폴리오 성과 데이터
- `GET /api/portfolio/{user_id}/risk-analysis` - 포트폴리오 리스크 분석
- `POST /api/portfolio/{user_id}/add` - 포트폴리오에 주식 추가
- `DELETE /api/portfolio/{user_id}/{symbol}` - 포트폴리오에서 주식 제거

### AI 분석
- `GET /api/ai-analysis/{symbol}` - AI 분석 결과
- `GET /api/ai-agent/daily-report` - 일일 AI 리포트
- `POST /api/ai-agent/feedback` - AI 분석 피드백 제출

### 챗봇
- `POST /api/chatbot/message` - 챗봇 메시지 처리

### 프로필
- `GET /api/profile/{user_id}` - 사용자 프로필 조회
- `GET /api/profile/{user_id}/ai-recommendations` - 사용자 AI 추천 내역
- `GET /api/profile/{user_id}/recent-trades` - 사용자 최근 매매 이력
- `GET /api/profile/{user_id}/watchlist` - 사용자 관심 종목
- `PUT /api/profile/{user_id}` - 사용자 프로필 업데이트
- `PUT /api/profile/{user_id}/notifications` - 사용자 알림 설정 업데이트
- `POST /api/profile/{user_id}/goals` - 사용자 투자 목표 추가

## AI 분석 시스템

### 분석 프로세스
1. **3명의 AI 애널리스트**가 각각 다른 관점에서 분석
2. **트레이더**가 분석 결과를 바탕으로 투자 전략 제안
3. **3명의 리스크 관리자**가 위험 요소를 평가하고 조정
4. **최종 결론**과 리스크 조정 추천 제공

### 분석 요소
- 기술적 분석
- 기본적 분석
- 시장 동향 분석
- 리스크 평가
- 포트폴리오 다각화 고려

## 데이터 구조

### 주식 데이터
```json
{
  "symbol": "AAPL",
  "name": "Apple Inc.",
  "price": 150.25,
  "change": 2.15,
  "change_percent": 1.45,
  "volume": 45000000,
  "market_cap": 2500000000000,
  "timestamp": "2024-01-01T12:00:00"
}
```

### 포트폴리오 데이터
```json
{
  "user_id": "user123",
  "total_assets": 10520000,
  "total_profit": 520000,
  "total_profit_rate": 5.2,
  "cash_balance": 1200000,
  "items": [
    {
      "name": "삼성전자",
      "quantity": 100,
      "avg_price": 71000,
      "current_price": 81000,
      "profit_rate": 14.1,
      "profit": 1000000,
      "sector": "전자"
    }
  ]
}
```

## 향후 개발 계획

- [ ] 실시간 차트 기능 추가
- [ ] 알림 시스템 구현
- [ ] 모바일 앱 개발
- [ ] 고급 AI 분석 기능
- [ ] 소셜 트레이딩 기능
- [ ] 백테스팅 도구

## 라이선스

이 프로젝트는 MIT 라이선스 하에 배포됩니다.

## 기여하기

1. Fork the Project
2. Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3. Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the Branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 문의

프로젝트에 대한 문의사항이 있으시면 이슈를 생성해주세요.

---

**퀀트AI** - 스마트한 투자 결정을 위한 AI 기반 금융 플랫폼 